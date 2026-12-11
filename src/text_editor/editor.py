import pyperclip
from .buffer import Buffer
from .cursor import Cursor
from .files import open_document, save_document

class Editor:
    def __init__(self, file_path="untitled.txt"):
        self.file_path = file_path

        content = open_document(file_path)

        self.buffer = Buffer(file_path, content)
        self.cursor = Cursor()
        self.undo_stack = []
        self.redo_stack = []
        self.history_limit = 100

    def move_left(self):
        self.cursor.move_left()
        self._update_active_selection()

    def move_right(self):
        line = self.buffer.get_line(self.cursor.row)
        self.cursor.move_right(len(line))
        self._update_active_selection()

    def move_up(self):
        self.cursor.move_up(self.buffer.lines)
        self._update_active_selection()

    def move_down(self):
        self.cursor.move_down(self.buffer.lines)
        self._update_active_selection()

    def _update_active_selection(self):
        if self.cursor.selection_start is not None:
            self.cursor.update_selection()


    def insert_text(self, text):
        self.save_history()
        self.buffer.insert(
            self.cursor.row,
            self.cursor.col,
            text
        )

        self.cursor.col += len(text)
        self.cursor.preferred_col = self.cursor.col
 
    def delete_character(self):
        if self.cursor.col > 0:
            self.save_history()
            self.cursor.move_left()
            self.buffer.delete(
                self.cursor.row,
                self.cursor.col
            )

        elif self.cursor.row > 0:
            self.save_history()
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

    def save_as(self, file_path):
        save_document(file_path, self.buffer.get_text())

        self.file_path = str(file_path)
        self.buffer.name = str(file_path)
        self.buffer.mark_saved()

    def insert_newline(self):
        self.save_history()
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
            self.save_history()
            self.buffer.delete(self.cursor.row, self.cursor.col)
        elif self.cursor.row < len(self.buffer.lines) - 1:
            self.save_history()
            self.buffer.join_with_next(self.cursor.row)

        self.cursor.preferred_col = self.cursor.col


    def delete_line(self):
        self.save_history()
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

    def save_history(self):
        state = (
            self.buffer.get_text(),
            self.cursor.row,
            self.cursor.col,
            self.buffer.modified
        )

        self.undo_stack.append(state)

        if len(self.undo_stack) > self.history_limit:
            self.undo_stack.pop(0)

        self.redo_stack.clear()


    def undo(self):
        if not self.undo_stack:
            return

        # Save the current state for Redo.
        current_state = (
            self.buffer.get_text(),
            self.cursor.row,
            self.cursor.col,
            self.buffer.modified
        )
        self.redo_stack.append(current_state)

        # Restore the previous state.
        content, row, col, modified = self.undo_stack.pop()
        self.buffer.restore(content)
        self.buffer.modified = modified
        self.cursor.row = row
        self.cursor.col = col
        self.cursor.preferred_col = col


    def redo(self):
        if not self.redo_stack:
            return

        # Save the current state for Undo.
        current_state = (
            self.buffer.get_text(),
            self.cursor.row,
            self.cursor.col,
            self.buffer.modified
        )
        self.undo_stack.append(current_state)

        # Restore the next state.
        content, row, col, modified = self.redo_stack.pop()
        self.buffer.restore(content)
        self.buffer.modified = modified
        self.cursor.row = row
        self.cursor.col = col
        self.cursor.preferred_col = col

    def insert_tab(self):
        self.insert_text("  ")

    def open_file(self, file_path):
        content = open_document(file_path)

        self.file_path = file_path
        self.buffer = Buffer(file_path, content)
        self.cursor = Cursor()

        self.undo_stack.clear()
        self.redo_stack.clear()

    def move_left_select(self):
        self.cursor.start_selection()
        self.cursor.move_left()
        self.cursor.update_selection()

    def move_right_select(self):
        self.cursor.start_selection()
        line = self.buffer.get_line(self.cursor.row)
        self.cursor.move_right(len(line))
        self.cursor.update_selection()

    def move_up_select(self):
        self.cursor.start_selection()
        self.cursor.move_up(self.buffer.lines)
        self.cursor.update_selection()

    def move_down_select(self):
        self.cursor.start_selection()
        self.cursor.move_down(self.buffer.lines)
        self.cursor.update_selection()

    def toggle_selection(self):
        if self.cursor.selection_start is None:
            self.cursor.start_selection()
            self.cursor.update_selection()
        else:
            self.cursor.clear_selection()
    def copy_selection(self):
        if not self.cursor.has_selection():
            return

        start, end = sorted((
            self.cursor.selection_start,
            self.cursor.selection_end
        ))

        lines = self.buffer.lines

        if start[0] == end[0]:
            selected_text = lines[start[0]][start[1]:end[1]]
        else:
            selected_lines = [lines[start[0]][start[1]:]]
            selected_lines.extend(lines[start[0] + 1:end[0]])
            selected_lines.append(lines[end[0]][:end[1]])
            selected_text = "\n".join(selected_lines)

        pyperclip.copy(selected_text)
    
    def cut_selection(self):
        if not self.cursor.has_selection():
            return

        self.save_history()
        self.copy_selection()

        start, end = sorted((
            self.cursor.selection_start,
            self.cursor.selection_end
        ))

        lines = self.buffer.lines

        if start[0] == end[0]:
            line = lines[start[0]]
            lines[start[0]] = line[:start[1]] + line[end[1]:]
        else:
            first_part = lines[start[0]][:start[1]]
            last_part = lines[end[0]][end[1]:]

            lines[start[0]:end[0] + 1] = [
                first_part + last_part
            ]

        self.buffer.modified = True

        self.cursor.row = start[0]
        self.cursor.col = start[1]
        self.cursor.preferred_col = start[1]
        self.cursor.clear_selection()

    
    def paste_clipboard(self):
        text = pyperclip.paste()

        if not text:
            return

        # Normalize Windows line endings.
        text = text.replace("\r\n", "\n").replace("\r", "\n")

        self.save_history()

        # Remove an active selection without changing the clipboard.
        if self.cursor.has_selection():
            start, end = sorted((
                self.cursor.selection_start,
                self.cursor.selection_end
            ))

            first_part = self.buffer.lines[start[0]][:start[1]]
            last_part = self.buffer.lines[end[0]][end[1]:]

            self.buffer.lines[start[0]:end[0] + 1] = [
                first_part + last_part
            ]

            self.cursor.row = start[0]
            self.cursor.col = start[1]

        # Insert the clipboard contents.
        line = self.buffer.lines[self.cursor.row]
        prefix = line[:self.cursor.col]
        suffix = line[self.cursor.col:]

        parts = text.split("\n")

        if len(parts) == 1:
            self.buffer.lines[self.cursor.row] = (
                prefix + parts[0] + suffix
            )
            self.cursor.col += len(parts[0])
        else:
            replacement = [prefix + parts[0]]
            replacement.extend(parts[1:-1])
            replacement.append(parts[-1] + suffix)

            self.buffer.lines[
                self.cursor.row:self.cursor.row + 1
            ] = replacement

            self.cursor.row += len(parts) - 1
            self.cursor.col = len(parts[-1])

        self.cursor.preferred_col = self.cursor.col
        self.cursor.clear_selection()
        self.buffer.modified = True

