import json
from tm.machine import TuringMachine


def load_machine_from_json(filepath):
    file_obj = open(filepath, "r")
    raw_text = file_obj.read()
    file_obj.close()

    data = json.loads(raw_text)
    blank_symbol = "_"
    if "blank_symbol" in data:
        blank_symbol = data["blank_symbol"]

    transitions = {}
    for item in data["transitions"]:
        from_state = item["from_state"]
        read_symbol = item["read"]
        to_state = item["to_state"]
        write_symbol = item["write"]
        move_dir = item["move"]
        transitions[(from_state, read_symbol)] = (to_state, write_symbol, move_dir)

    machine = TuringMachine(
        data["states"],
        data["input_alphabet"],
        data["tape_alphabet"],
        transitions,
        data["start_state"],
        data["accept_state"],
        data["reject_state"],
        blank_symbol,
    )
    return machine