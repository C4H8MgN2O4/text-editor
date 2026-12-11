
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
    cursor = Cursor(row=5)

    cursor.move_up()

    assert cursor.row == 4


def test_move_down():
    cursor = Cursor()

    cursor.move_down(10)

    assert cursor.row == 1


def test_cursor_boundaries():
    cursor = Cursor()

    cursor.move_left()
    cursor.move_up()

    assert cursor.row == 0
    assert cursor.col == 0
