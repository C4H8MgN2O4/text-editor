
from text_editor.buffer import Buffer


def test_buffer_initialization():
    buffer = Buffer("test.txt", "Hello\nWorld")

    assert buffer.name == "test.txt"
    assert buffer.lines == ["Hello", "World"]
    assert not buffer.is_modified()


def test_insert():
    buffer = Buffer(content="Hello world")

    buffer.insert(0, 5, " wonderful")

    assert buffer.get_line(0) == "Hello wonderful world"
    assert buffer.is_modified()


def test_delete():
    buffer = Buffer(content="Hello")

    buffer.delete(0, 1)

    assert buffer.get_line(0) == "Hllo"


def test_insert_line():
    buffer = Buffer(content="Hello\nWorld")

    buffer.insert_line(1, "Beautiful")

    assert buffer.lines == ["Hello", "Beautiful", "World"]


def test_delete_line():
    buffer = Buffer(content="Hello\nWorld")

    buffer.delete_line(0)

    assert buffer.lines == ["World"]


def test_mark_saved():
    buffer = Buffer(content="Hello")

    buffer.insert(0, 5, "!")

    buffer.mark_saved()

    assert not buffer.is_modified()
