
import curses


def run_terminal(editor):
    curses.wrapper(main, editor)


def main(stdscr, editor):
    curses.curs_set(1)

    while True:
        stdscr.erase()

        height, width = stdscr.getmaxyx()

        for row, line in enumerate(editor.buffer.lines[:height]):
            stdscr.addnstr(row, 0, line, width - 1)

        cursor_row = min(editor.cursor.row, height - 1)
        cursor_col = min(editor.cursor.col, width - 1)

        stdscr.move(cursor_row, cursor_col)
        stdscr.refresh()

        key = stdscr.getch()

        if key == 27:  # Escape
            break
        elif key == curses.KEY_LEFT:
            editor.move_left()
        elif key == curses.KEY_RIGHT:
            editor.move_right()
        elif key == curses.KEY_UP:
            editor.move_up()
        elif key == curses.KEY_DOWN:
            editor.move_down()
