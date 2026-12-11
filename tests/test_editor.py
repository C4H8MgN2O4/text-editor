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
