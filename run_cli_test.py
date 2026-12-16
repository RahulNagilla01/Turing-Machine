from tm.parser import load_machine_from_json


def print_snapshot(snap):
    positions = snap["tape_positions"]
    symbols = snap["tape_symbols"]
    head_pos = snap["head_position"]

    cells_line = ""
    pointer_line = ""

    for i in range(len(positions)):
        pos = positions[i]
        sym = symbols[i]
        cell_text = "[" + sym + "]"
        cells_line = cells_line + " " + cell_text

        if pos == head_pos:
            pointer_line = pointer_line + "  ^ "
        else:
            pointer_line = pointer_line + "    "

    print("Step:", snap["step"], "| State:", snap["state"], "| Status:", snap["status"])
    print("Tape:   " + cells_line)
    print("Head:   " + pointer_line)
    print("-" * 50)


def main():
    machine = load_machine_from_json("examples/equal_zeros_ones.json")
    test_inputs = ["0011", "000111", "011", "10"]

    for test_str in test_inputs:
        print("=== Testing input:", test_str, "===")
        machine.load_input(test_str)
        print_snapshot(machine.get_snapshot())

        while machine.status == "RUNNING" and machine.step_count < 200:
            machine.step()
            print_snapshot(machine.get_snapshot())

        print("Final Result for '" + test_str + "':", machine.status)
        print()


if __name__ == "__main__":
    main()