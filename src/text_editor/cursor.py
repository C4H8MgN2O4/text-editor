class Cursor:
    def __init__(self, row=0, col=0):
        self.row = row
        self.col = col
        self.preferred_col = col

    def move_left(self):
        if self.col > 0:
            self.col -= 1

        self.preferred_col = self.col

    def move_right(self, line_length):
        if self.col < line_length:
            self.col += 1

        self.preferred_col = self.col

    def move_up(self, lines):
        if self.row > 0:
            self.row -= 1

        self.col = min(
            self.preferred_col,
            len(lines[self.row])
        )

    def move_down(self, lines):
        if self.row < len(lines) - 1:
            self.row += 1

        self.col = min(
            self.preferred_col,
            len(lines[self.row])
        )
