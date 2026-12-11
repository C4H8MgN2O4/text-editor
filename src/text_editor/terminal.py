
import curses


def run_terminal(editor):
    curses.wrapper(main, editor)


def main(stdscr, editor):
    curses.curs_set(1)

    while True:
        stdscr.erase()

        height, width = stdscr.getmaxyx()

        for row, line in enumerate(editor.buffer.lines[:height]):
            stdscr.addnstr(row, 0, line, max(0, width - 1))

        cursor_row = min(editor.cursor.row, height - 1)
        cursor_col = min(editor.cursor.col, width - 1)

        stdscr.move(cursor_row, cursor_col)
        stdscr.refresh()

        key = stdscr.get_wch()

        # Quit
        if key == "\x1b":
            break

        # Save: Ctrl+S
        elif key == "\x13":
            editor.save()

        # Enter
        elif key in ("\n", "\r"):
            editor.insert_newline()

        # Backspace
        elif key in ("\b", "\x7f", curses.KEY_BACKSPACE):
            editor.delete_character()

        # Arrow keys
        elif key == curses.KEY_LEFT:
            editor.move_left()
        elif key == curses.KEY_RIGHT:
            editor.move_right()
        elif key == curses.KEY_UP:
            editor.move_up()
        elif key == curses.KEY_DOWN:
            editor.move_down()

        # Ordinary typed characters
        elif isinstance(key, str) and key.isprintable():
            editor.insert_text(key)
