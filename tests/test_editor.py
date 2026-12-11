import pyperclip
from text_editor.editor import Editor

def test_editor_insert_newline(tmp_path):
    editor = Editor(str(tmp_path / "test.txt"))

    editor.insert_text("HelloWorld")
    editor.cursor.col = 5
    editor.insert_newline()

    assert editor.buffer.lines == ["Hello", "World"]
    assert editor.cursor.row == 1
    assert editor.cursor.col == 0

def test_editor_delete_at_start_of_line(tmp_path):
    editor = Editor(str(tmp_path / "test.txt"))

    editor.insert_text("Hello")
    editor.insert_newline()
    editor.insert_text("World")

    editor.cursor.col = 0
    editor.delete_character()

    assert editor.buffer.lines == ["HelloWorld"]
    assert editor.cursor.row == 0
    assert editor.cursor.col == 5

def test_delete_character_forward():
    editor = Editor()
    editor.buffer.lines = ["Hello"]
    editor.cursor.col = 1

    editor.delete_character_forward()

    assert editor.buffer.lines == ["Hllo"]
    assert editor.cursor.col == 1

def test_delete_at_end_of_line():
    editor = Editor()
    editor.buffer.lines = ["Hello", "world"]
    editor.cursor.col = 5

    editor.delete_character_forward()

    assert editor.buffer.lines == ["Helloworld"]
    assert editor.cursor.col == 5

def test_delete_at_end_of_document():
    editor = Editor()
    editor.buffer.lines = ["Hello"]
    editor.cursor.col = 5

    editor.delete_character_forward()

    assert editor.buffer.lines == ["Hello"]

def test_delete_line():
    editor = Editor()
    editor.buffer.lines = ["First", "Second", "Third"]
    editor.cursor.row = 1
    editor.cursor.col = 3

    editor.delete_line()

    assert editor.buffer.lines == ["First", "Third"]
    assert editor.cursor.row == 1
    assert editor.cursor.col == 3

def test_save_history():
    editor = Editor()
    editor.buffer.lines = ["Hello"]
    editor.cursor.row = 0
    editor.cursor.col = 3

    editor.save_history()

    assert len(editor.undo_stack) == 1
    assert editor.undo_stack[0] == ("Hello", 0, 3, False)

def test_history_limit():
    editor = Editor()
    editor.history_limit = 2

    editor.buffer.lines = ["First"]
    editor.save_history()

    editor.buffer.lines = ["Second"]
    editor.save_history()

    editor.buffer.lines = ["Third"]
    editor.save_history()

    assert len(editor.undo_stack) == 2
    assert editor.undo_stack[0][0] == "Second"
    assert editor.undo_stack[1][0] == "Third"

def test_save_history_clears_redo():
    editor = Editor()
    editor.redo_stack.append(("Old text", 0, 0, False))

    editor.save_history()

    assert editor.redo_stack == []

def test_undo():
    editor = Editor()
    editor.buffer.lines = ["Before"]

    editor.save_history()

    editor.buffer.lines = ["After"]
    editor.buffer.modified = True

    editor.undo()

    assert editor.buffer.get_text() == "Before"
    assert editor.buffer.modified is False


def test_redo():
    editor = Editor()
    editor.buffer.lines = ["Before"]

    editor.save_history()

    editor.buffer.lines = ["After"]
    editor.buffer.modified = True

    editor.undo()
    editor.redo()

    assert editor.buffer.get_text() == "After"
    assert editor.buffer.modified is True

def test_insert_tab():
    editor = Editor()
    editor.buffer.lines = ["Hello"]
    editor.cursor.col = 2

    editor.insert_tab()

    assert editor.buffer.lines == ["He  llo"]
    assert editor.cursor.col == 4
    assert editor.buffer.is_modified()

def test_save_as(tmp_path):
    editor = Editor()
    editor.buffer.lines = ["Hello world"]
    editor.buffer.modified = True

    new_file = tmp_path / "new_document.md"

    editor.save_as(new_file)

    assert new_file.read_text(encoding="utf-8") == "Hello world"
    assert editor.file_path == str(new_file)
    assert editor.buffer.name == str(new_file)
    assert not editor.buffer.is_modified()

def test_open_file(tmp_path):
    file_path = tmp_path / "notes.txt"
    file_path.write_text("Hello\nWorld", encoding="utf-8")

    editor = Editor()
    editor.open_file(file_path)

    assert editor.buffer.get_text() == "Hello\nWorld"
    assert editor.file_path == file_path
    assert editor.buffer.name == file_path
    assert editor.cursor.row == 0
    assert editor.cursor.col == 0


def test_open_file_clears_history(tmp_path):
    file_path = tmp_path / "notes.txt"
    file_path.write_text("New document", encoding="utf-8")

    editor = Editor()
    editor.insert_text("Old document")
    editor.undo_stack.append(("old", 0, 0, True))
    editor.redo_stack.append(("old", 0, 0, True))

    editor.open_file(file_path)

    assert editor.undo_stack == []
    assert editor.redo_stack == []


def test_open_nonexistent_file(tmp_path):
    file_path = tmp_path / "new_notes.txt"

    editor = Editor()
    editor.open_file(file_path)

    assert editor.buffer.get_text() == ""
    assert editor.file_path == file_path
    
def test_copy_selection():
    editor = Editor()
    editor.buffer.restore("The quick brown fox")

    editor.cursor.selection_start = (0, 4)
    editor.cursor.selection_end = (0, 9)

    editor.copy_selection()

    assert pyperclip.paste() == "quick"

def test_copy_multiline_selection():
    editor = Editor()
    editor.buffer.restore("First line\n    Second line\nThird line")

    editor.cursor.selection_start = (0, 0)
    editor.cursor.selection_end = (1, 15)

    editor.copy_selection()

    assert pyperclip.paste() == "First line\n    Second line"

def test_cut_selection():
    editor = Editor()
    editor.buffer.restore("The quick brown fox")

    editor.cursor.selection_start = (0, 4)
    editor.cursor.selection_end = (0, 9)

    editor.cut_selection()

    assert editor.buffer.get_text() == "The  brown fox"
    assert pyperclip.paste() == "quick"
    assert not editor.cursor.has_selection()


def test_cut_multiline_selection():
    editor = Editor()
    editor.buffer.restore("First line\n    Second line\nThird line")

    editor.cursor.selection_start = (0, 0)
    editor.cursor.selection_end = (1, 15)

    editor.cut_selection()

    assert editor.buffer.get_text() == "\nThird line"
    assert pyperclip.paste() == "First line\n    Second line"


def test_undo_cut():
    editor = Editor()
    editor.buffer.restore("Hello world")

    editor.cursor.selection_start = (0, 0)
    editor.cursor.selection_end = (0, 5)

    editor.cut_selection()
    editor.undo()

    assert editor.buffer.get_text() == "Hello world"


def test_paste_single_line():
    editor = Editor()
    editor.buffer.restore("Hello world")
    editor.cursor.col = 5
    pyperclip.copy(" beautiful")

    editor.paste_clipboard()

    assert editor.buffer.get_text() == "Hello beautiful world"
    assert editor.cursor.col == 15


def test_paste_multiline():
    editor = Editor()
    editor.buffer.restore("Hello world")
    editor.cursor.col = 5
    pyperclip.copy(" beautiful\nwide")

    editor.paste_clipboard()

    assert editor.buffer.get_text() == "Hello beautiful\nwide world"
    assert editor.cursor.row == 1
    assert editor.cursor.col == 4

def test_paste_replaces_selection():
    editor = Editor()
    editor.buffer.restore("The quick brown fox")
    editor.cursor.selection_start = (0, 4)
    editor.cursor.selection_end = (0, 9)
    editor.cursor.row = 0
    editor.cursor.col = 9
    pyperclip.copy("slow")

    editor.paste_clipboard()

    assert editor.buffer.get_text() == "The slow brown fox"
    assert not editor.cursor.has_selection()

def test_undo_paste():
    editor = Editor()
    editor.buffer.restore("Hello world")
    editor.cursor.col = 5
    pyperclip.copy(" beautiful")

    editor.paste_clipboard()
    editor.undo()

    assert editor.buffer.get_text() == "Hello world"
