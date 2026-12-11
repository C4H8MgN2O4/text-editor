
class Cursor:
    def __init__(self, row=0, col=0):
        self.row = row
        self.col = col

    def move_left(self):
        if self.col > 0:
            self.col -= 1

    def move_right(self, line_length):
        if self.col < line_length:
            self.col += 1

    def move_up(self):
        if self.row > 0:
            self.row -= 1

    def move_down(self, total_lines):
        if self.row < total_lines - 1:
            self.row += 1
