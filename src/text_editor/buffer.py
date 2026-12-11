
class Buffer:
    def __init__(self, name="untitled", content=""):
        self.name = name
        self.lines = content.split("\n")

        if not self.lines:
            self.lines = [""]

        self.modified = False

    def insert(self, row, col, text):
        line = self.lines[row]
        self.lines[row] = (
            line[:col] + text + line[col:]
        )
        self.modified = True

    def delete(self, row, col):
        line = self.lines[row]

        if col < len(line):
            self.lines[row] = (
                line[:col] + line[col + 1:]
            )
            self.modified = True

    def insert_line(self, row, text=""):
        self.lines.insert(row, text)
        self.modified = True

    def delete_line(self, row):
        if len(self.lines) > 1:
            self.lines.pop(row)
            self.modified = True
        else:
            self.lines[0] = ""
            self.modified = True
    
    def get_line(self, row):
        return self.lines[row]

    def get_text(self):
        return "\n".join(self.lines)

    def is_modified(self):
        return self.modified

    def mark_saved(self):
        self.modified = False


    def split_line(self, row, col):
        line = self.lines[row]

        self.lines[row] = line[:col]
        self.lines.insert(row + 1, line[col:])

        self.modified = True


    def join_with_previous(self, row):
        if row == 0:
            return 0

        previous_row = row - 1
        previous_col = len(self.lines[previous_row])

        self.lines[previous_row] += self.lines[row]
        self.lines.pop(row)

        self.modified = True

        return previous_col

    def join_with_next(self, row):
        if row >= len(self.lines) - 1:
            return

        self.lines[row] += self.lines[row + 1]
        self.lines.pop(row + 1)
        self.modified = True
    
    def restore(self, content):
        self.lines = content.split("\n")
        self.modified = True
