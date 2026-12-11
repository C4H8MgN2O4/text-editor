
from text_editor.editor import Editor


def test_editor_initialization(tmp_path):
    file_path = tmp_path / "test.txt"
    file_path.write_text("Hello", encoding="utf-8")

    editor = Editor(str(file_path))

    assert editor.buffer.get_text() == "Hello"
    assert editor.cursor.row == 0
    assert editor.cursor.col == 0


def test_editor_insert_text(tmp_path):
    editor = Editor(str(tmp_path / "test.txt"))

    editor.insert_text("Hello")

    assert editor.buffer.get_text() == "Hello"
    assert editor.cursor.col == 5


def test_editor_move_right(tmp_path):
    editor = Editor(str(tmp_path / "test.txt"))

    editor.insert_text("Hello")
    editor.move_right()

    assert editor.cursor.col == 5


def test_editor_delete_character(tmp_path):
    editor = Editor(str(tmp_path / "test.txt"))

    editor.insert_text("Hello")
    editor.delete_character()

    assert editor.buffer.get_text() == "Hell"
    assert editor.cursor.col == 4


def test_editor_save(tmp_path):
    file_path = tmp_path / "test.txt"
    editor = Editor(str(file_path))

    editor.insert_text("Hello")
    editor.save()

    assert file_path.read_text(encoding="utf-8") == "Hello"
    assert not editor.buffer.is_modified()
