class Tape:
    def __init__(self, input_string="", blank_symbol="_"):
        self.blank_symbol = blank_symbol
        self.cells = {}
        self.head_position = 0

        index = 0
        for char in input_string:
            self.cells[index] = char
            index = index + 1

    def read(self):
        if self.head_position in self.cells:
            return self.cells[self.head_position]
        return self.blank_symbol

    def write(self, symbol):
        if symbol == self.blank_symbol:
            if self.head_position in self.cells:
                del self.cells[self.head_position]
        else:
            self.cells[self.head_position] = symbol

    def move_left(self):
        self.head_position = self.head_position - 1

    def move_right(self):
        self.head_position = self.head_position + 1

    def get_fixed_window(self, start=-2, end=14):
        positions = []
        symbols = []
        pos = start
        while pos <= end:
            positions.append(pos)
            if pos in self.cells:
                symbols.append(self.cells[pos])
            else:
                symbols.append(self.blank_symbol)
            pos = pos + 1
        return positions, symbols