from tm.tape import Tape


class TuringMachine:
    def __init__(
        self,
        states,
        input_alphabet,
        tape_alphabet,
        transitions,
        start_state,
        accept_state,
        reject_state,
        blank_symbol="_",
    ):
        self.states = states
        self.input_alphabet = input_alphabet
        self.tape_alphabet = tape_alphabet
        self.transitions = transitions
        self.start_state = start_state
        self.accept_state = accept_state
        self.reject_state = reject_state
        self.blank_symbol = blank_symbol

        self.current_state = start_state
        self.tape = Tape(blank_symbol, blank_symbol)
        self.step_count = 0
        self.status = "READY"

    def load_input(self, input_string):
        for symbol in input_string:
            if symbol not in self.input_alphabet:
                raise ValueError("Invalid symbol: " + symbol)

        self.tape = Tape(input_string, self.blank_symbol)
        self.current_state = self.start_state
        self.step_count = 0
        self.status = "RUNNING"

    def step(self):
        if self.status == "ACCEPTED" or self.status == "REJECTED":
            return self.status

        if self.current_state == self.accept_state:
            self.status = "ACCEPTED"
            return self.status

        if self.current_state == self.reject_state:
            self.status = "REJECTED"
            return self.status

        current_symbol = self.tape.read()
        key = (self.current_state, current_symbol)

        if key not in self.transitions:
            self.current_state = self.reject_state
            self.status = "REJECTED"
            return self.status

        rule = self.transitions[key]
        next_state = rule[0]
        write_symbol = rule[1]
        direction = rule[2]

        self.tape.write(write_symbol)

        if direction == "R":
            self.tape.move_right()
        elif direction == "L":
            self.tape.move_left()

        self.current_state = next_state
        self.step_count = self.step_count + 1

        if self.current_state == self.accept_state:
            self.status = "ACCEPTED"
        elif self.current_state == self.reject_state:
            self.status = "REJECTED"
        else:
            self.status = "RUNNING"

        return self.status

    def get_snapshot(self):
        positions, symbols = self.tape.get_fixed_window(-2, 14)
        snapshot = {}
        snapshot["step"] = self.step_count
        snapshot["state"] = self.current_state
        snapshot["head_position"] = self.tape.head_position
        snapshot["read_symbol"] = self.tape.read()
        snapshot["tape_positions"] = positions
        snapshot["tape_symbols"] = symbols
        snapshot["status"] = self.status
        return snapshot