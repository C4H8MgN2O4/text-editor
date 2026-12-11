class Cursor:
    def __init__(self, row=0, col=0):
        self.row = row
        self.col = col
        self.preferred_col = col

        self.selection_start = None
        self.selection_end = None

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

    def start_selection(self):
        if self.selection_start is None:
            self.selection_start = (self.row, self.col)

    def clear_selection(self):
        self.selection_start = None
        self.selection_end = None

    def update_selection(self):
        if self.selection_start is not None:
            self.selection_end = (self.row, self.col)

    def has_selection(self):
        return (
            self.selection_start is not None
            and self.selection_end is not None
            and self.selection_start != self.selection_end
        )
