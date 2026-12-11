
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

    def save(self):
        save_document(
            self.file_path,
            self.buffer.get_text()
        )

        self.buffer.mark_saved()
