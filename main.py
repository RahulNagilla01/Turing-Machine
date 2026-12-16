import json
import streamlit as st
import os
from tm.parser import load_machine_from_json
from tm.machine import TuringMachine


def build_machine_from_text(json_text):
    data = json.loads(json_text)
    blank_symbol = "_"
    if "blank_symbol" in data:
        blank_symbol = data["blank_symbol"]

    transitions = {}
    for item in data["transitions"]:
        key = (item["from_state"], item["read"])
        transitions[key] = (item["to_state"], item["write"], item["move"])

    return TuringMachine(
        data["states"],
        data["input_alphabet"],
        data["tape_alphabet"],
        transitions,
        data["start_state"],
        data["accept_state"],
        data["reject_state"],
        blank_symbol,
    )


def render_tape(positions, symbols, head_pos):
    html = "<div style='white-space:nowrap; overflow-x:auto; padding:8px 0;'>"
    i = 0
    while i < len(positions):
        pos = positions[i]
        sym = symbols[i]

        border = "#888888"
        bg = "#f8f9fa"
        marker = "<div style='font-size:11px; color:transparent;'>.</div>"

        if pos == head_pos:
            border = "#ff4b4b"
            bg = "#ffe8e8"
            marker = "<div style='font-size:11px; color:#ff4b4b; font-weight:bold;'>HEAD ▲</div>"

        box = (
            "<div style='display:inline-block; margin:3px; text-align:center; font-family:monospace;'>"
            "<div style='font-size:11px; color:#666;'>" + str(pos) + "</div>"
            "<div style='width:42px; height:42px; line-height:42px; font-size:18px; font-weight:bold; "
            "border:2px solid " + border + "; border-radius:6px; background:" + bg + "; color:#111;'>"
            + str(sym)
            + "</div>"
            + marker
            + "</div>"
        )
        html = html + box
        i = i + 1

    html = html + "</div>"
    return html


def main():
    st.set_page_config(page_title="Turing Machine Simulator", layout="wide")
    st.title("Turing Machine Simulator")
    st.write("Step through tape read/write operations, head movements, and state transitions.")

    default_path = "examples/equal_zeros_ones.json"
    default_file = open(default_path, "r")
    default_json = default_file.read()
    default_file.close()

    example_files = [
            "examples/equal_zeros_ones.json",
            "examples/bit_flipper.json",
            "examples/even_zeros.json",
        ]
    available_files = []
    for path in example_files:
            if os.path.exists(path):
                available_files.append(path)
    
    selected_file = st.sidebar.selectbox("Choose Example Machine", available_files)
    sample_file = open(selected_file, "r")
    default_json = sample_file.read()
    sample_file.close()

    json_text = st.sidebar.text_area("Machine JSON", default_json, height=280)
    input_str = st.sidebar.text_input("Input String", "0011")
    reset_clicked = st.sidebar.button("Load / Reset")

    if "tm" not in st.session_state or reset_clicked:
        try:
            machine = build_machine_from_text(json_text)
            machine.load_input(input_str)
            st.session_state.tm = machine
            st.session_state.log = [machine.get_snapshot()]
            st.session_state.error_msg = ""
        except Exception as err:
            st.session_state.error_msg = str(err)

    if st.session_state.error_msg != "":
        st.error("Error: " + st.session_state.error_msg)
        return

    machine = st.session_state.tm

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("State", str(machine.current_state))
    col2.metric("Head Index", str(machine.tape.head_position))
    col3.metric("Steps", str(machine.step_count))
    col4.metric("Status", str(machine.status))

    snap = machine.get_snapshot()
    st.markdown(
        render_tape(snap["tape_positions"], snap["tape_symbols"], snap["head_position"]),
        unsafe_allow_html=True,
    )

    is_done = machine.status == "ACCEPTED" or machine.status == "REJECTED"
    step_clicked = st.button("Next Step", disabled=is_done)
    run_clicked = st.button("Run Until Halt", disabled=is_done)

    if step_clicked:
        machine.step()
        st.session_state.log.append(machine.get_snapshot())
        st.rerun()

    if run_clicked:
        safety_limit = 500
        count = 0
        while machine.status == "RUNNING" and count < safety_limit:
            machine.step()
            st.session_state.log.append(machine.get_snapshot())
            count = count + 1
        st.rerun()

    st.subheader("Step History")
    rows = []
    for entry in st.session_state.log:
        row = {}
        row["Step"] = entry["step"]
        row["State"] = entry["state"]
        row["Head"] = entry["head_position"]
        row["Read"] = entry["read_symbol"]
        row["Status"] = entry["status"]
        rows.append(row)

    st.dataframe(rows, hide_index=True)


if __name__ == "__main__":
    main()