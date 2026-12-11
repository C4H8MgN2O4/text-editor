
from .buffer import Buffer
from .cursor import Cursor
from .files import open_document, save_document


class Editor:
    def __init__(self, file_path="untitled.txt"):
        self.file_path = file_path

        content = open_document(file_path)

        self.buffer = Buffer(file_path, content)
        self.cursor = Cursor()

    def move_left(self):
        self.cursor.move_left()

    def move_right(self):
        line = self.buffer.get_line(self.cursor.row)
        self.cursor.move_right(len(line))

    def move_up(self):
        self.cursor.move_up(self.buffer.lines)

    def move_down(self):
        self.cursor.move_down(self.buffer.lines)

    def insert_text(self, text):
        self.buffer.insert(
            self.cursor.row,
            self.cursor.col,
            text
        )

        self.cursor.col += len(text)
        self.cursor.preferred_col = self.cursor.col

    
    def delete_character(self):
        if self.cursor.col > 0:
            self.cursor.move_left()

            self.buffer.delete(
                self.cursor.row,
                self.cursor.col
            )

        elif self.cursor.row > 0:
            self.cursor.col = self.buffer.join_with_previous(
                self.cursor.row
            )

            self.cursor.row -= 1
            self.cursor.preferred_col = self.cursor.col

    def save(self):
        save_document(
            self.file_path,
            self.buffer.get_text()
        )

        self.buffer.mark_saved()

    def insert_newline(self):
        self.buffer.split_line(
            self.cursor.row,
            self.cursor.col
        )

        self.cursor.row += 1
        self.cursor.col = 0
        self.cursor.preferred_col = 0

    
    def delete_character_forward(self):
        line = self.buffer.get_line(self.cursor.row)

        if self.cursor.col < len(line):
            self.buffer.delete(self.cursor.row, self.cursor.col)
        elif self.cursor.row < len(self.buffer.lines) - 1:
            self.buffer.join_with_next(self.cursor.row)

        self.cursor.preferred_col = self.cursor.col


    def delete_line(self):
        self.buffer.delete_line(self.cursor.row)

        # Keep the cursor within the document.
        if self.cursor.row >= len(self.buffer.lines):
            self.cursor.row = len(self.buffer.lines) - 1

        # Keep the cursor within the current line.
        self.cursor.col = min(
            self.cursor.col,
            len(self.buffer.lines[self.cursor.row])
        )

        self.cursor.preferred_col = self.cursor.col
