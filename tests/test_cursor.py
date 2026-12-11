
from text_editor.cursor import Cursor


def test_initial_position():
    cursor = Cursor()

    assert cursor.row == 0
    assert cursor.col == 0


def test_move_left():
    cursor = Cursor(col=5)

    cursor.move_left()

    assert cursor.col == 4


def test_move_right():
    cursor = Cursor()

    cursor.move_right(10)

    assert cursor.col == 1


def test_move_up():
    cursor = Cursor(row=1)
    lines = ["Hello", "World"]

    cursor.move_up(lines)

    assert cursor.row == 0


def test_move_down():
    cursor = Cursor()
    lines = ["Hello", "World"]

    cursor.move_down(lines)

    assert cursor.row == 1


def test_vertical_movement_preserves_preferred_column():
    cursor = Cursor(row=0, col=10)

    lines = [
        "This is a long line.",
        "Short",
        "Another long line."
    ]

    cursor.move_down(lines)
    assert cursor.col == 5

    cursor.move_down(lines)
    assert cursor.col == 10


def test_cursor_boundaries():
    cursor = Cursor()
    lines = ["Hello"]

    cursor.move_left()
    cursor.move_up(lines)

    assert cursor.row == 0
    assert cursor.col == 0
