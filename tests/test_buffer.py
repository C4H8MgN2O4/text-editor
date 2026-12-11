from text_editor.buffer import Buffer

def test_split_line():
    buffer = Buffer(content="Hello world")

    buffer.split_line(0, 5)

    assert buffer.lines == ["Hello", " world"]
    assert buffer.is_modified()


def test_join_with_previous():
    buffer = Buffer(content="Hello\nworld")

    col = buffer.join_with_previous(1)

    assert buffer.lines == ["Helloworld"]
    assert col == 5
    assert buffer.is_modified()


def test_join_with_next():
    buffer = Buffer(content="Hello\nworld")

    buffer.join_with_next(0)

    assert buffer.lines == ["Helloworld"]
    assert buffer.is_modified()


def test_delete_line():
    buffer = Buffer(content="First\nSecond\nThird")

    buffer.delete_line(1)

    assert buffer.lines == ["First", "Third"]
    assert buffer.is_modified()


def test_delete_only_line():
    buffer = Buffer(content="Hello")

    buffer.delete_line(0)

    assert buffer.lines == [""]
    assert buffer.is_modified()

def test_restore():
    buffer = Buffer(content="Old text")

    buffer.restore("New text")

    assert buffer.get_text() == "New text"
    assert buffer.is_modified()
