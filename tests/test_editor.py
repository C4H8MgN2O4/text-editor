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
