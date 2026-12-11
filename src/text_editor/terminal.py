import curses


def get_filename(stdscr, prompt):
    height, width = stdscr.getmaxyx()
    filename = ""

    while True:
        stdscr.move(height - 1, 0)
        stdscr.clrtoeol()
        stdscr.addstr(height - 1, 0, prompt + filename)
        stdscr.refresh()

        key = stdscr.get_wch()

        if key == "\x1b":
            return None

        elif key in ("\n", "\r"):
            return filename if filename else None

        elif key in ("\b", "\x7f", curses.KEY_BACKSPACE):
            filename = filename[:-1]

        elif isinstance(key, str) and key.isprintable():
            filename += key

def prompt_save_as(stdscr, editor):
    filename = get_filename(stdscr, "Save as: ")

    if filename:
        editor.save_as(filename)

def confirm_exit(stdscr, editor):
    if not editor.buffer.is_modified():
        return True

    height, width = stdscr.getmaxyx()
    message = "Unsaved changes. Save before exiting? (y/n/c)"

    stdscr.move(height - 1, 0)
    stdscr.clrtoeol()
    stdscr.addnstr(height - 1, 0, message, width - 1)
    stdscr.refresh()

    while True:
        key = stdscr.getch()

        if key in (ord("y"), ord("Y")):
            editor.save()
            return True

        elif key in (ord("n"), ord("N")):
            return True

        elif key in (ord("c"), ord("C"), 27):
            return False

def prompt_open_file(stdscr, editor):
    filename = get_filename(stdscr, "Open file: ")

    if filename:
        editor.open_file(filename)

def show_help(stdscr):
    height, width = stdscr.getmaxyx()

    help_lines = [
        "TEXT EDITOR - HELP / KEYMAP",
        "",
        "NAVIGATION",
        "Arrow Keys         Move cursor",
        "",
        "EDITING",
        "Enter              Insert newline",
        "Tab                Insert spaces",
        "Backspace          Delete backward",
        "Delete             Delete forward",
        "Ctrl + K           Delete line",
        "",
        "FILE OPERATIONS",
        "Ctrl + S           Save",
        "F2                 Save As",
        "F3                 Open File",
        "",
        "HISTORY",
        "Ctrl + Z           Undo",
        "Ctrl + Y           Redo",
        "",
        "F1                 Help / Keymap",
        "",
        "Ctrl + B           Back to document",
    ]

    stdscr.erase()

    for row, line in enumerate(help_lines):
        if row >= height:
            break

        stdscr.addnstr(row, 0, line, width - 1)

    stdscr.refresh()


def help_screen(stdscr):
    show_help(stdscr)

    while True:
        key = stdscr.get_wch()

        if key in "\x02":
            return


def run_terminal(editor):
    curses.wrapper(main, editor)


def main(stdscr, editor):
    curses.curs_set(1)

    scroll_row = 0
    scroll_col = 0

    while True:
        stdscr.erase()

        height, width = stdscr.getmaxyx()

        # Reserve the bottom row for the status bar.
        document_height = max(1, height - 1)
        visible_width = max(1, width - 1)

        # Keep the cursor visible vertically.
        if editor.cursor.row < scroll_row:
            scroll_row = editor.cursor.row
        elif editor.cursor.row >= scroll_row + document_height:
            scroll_row = editor.cursor.row - document_height + 1

        # Keep the cursor visible horizontally.
        if editor.cursor.col < scroll_col:
            scroll_col = editor.cursor.col
        elif editor.cursor.col >= scroll_col + visible_width:
            scroll_col = editor.cursor.col - visible_width + 1

        # Draw the document.
        for screen_row in range(document_height):
            document_row = scroll_row + screen_row

            if document_row >= len(editor.buffer.lines):
                break

            line = editor.buffer.lines[document_row]
            visible_line = line[scroll_col:scroll_col + visible_width]

            stdscr.addnstr(screen_row, 0, visible_line, visible_width)

        # Draw the status bar.
        filename = editor.buffer.name
        modified = "*" if editor.buffer.is_modified() else ""
        position = (
            f"Ln {editor.cursor.row + 1}, "
            f"Col {editor.cursor.col + 1}"
        )

        status = f"{filename}{modified} | {position}"

        stdscr.attron(curses.A_REVERSE)
        stdscr.addnstr(height - 1, 0, status, width - 1)
        stdscr.attroff(curses.A_REVERSE)

        # Position the cursor in the document area.
        screen_row = editor.cursor.row - scroll_row
        screen_col = editor.cursor.col - scroll_col

        stdscr.move(screen_row, screen_col)
        stdscr.refresh()

        key = stdscr.get_wch()

        # Quit
        if key == "\x1b":
            if confirm_exit(stdscr, editor):
                break

        # Save
        elif key == "\x13":
            editor.save()
        
        # open
        elif key == curses.KEY_F3:
            prompt_open_file(stdscr, editor)
        # Save as
        elif key == curses.KEY_F2:
            prompt_save_as(stdscr, editor)

        # Delete line
        elif key == "\x0b":
            editor.delete_line()
        # Undo
        elif key == "\x1a":
            editor.undo()

        # Redo
        elif key == "\x19":
            editor.redo()

        # Enter
        elif key in ("\n", "\r"):
            editor.insert_newline()

        # Backspace
        elif key in ("\b", "\x7f", curses.KEY_BACKSPACE):
            editor.delete_character()

        elif key == curses.KEY_DC:
            editor.delete_character_forward()

        #help screen
        elif key == curses.KEY_F1:
            help_screen(stdscr)

        # Arrow keys
        elif key == curses.KEY_LEFT:
            editor.move_left()
        elif key == curses.KEY_RIGHT:
            editor.move_right()
        elif key == curses.KEY_UP:
            editor.move_up()
        elif key == curses.KEY_DOWN:
            editor.move_down()

        # Tab
        elif key == "\t":
            editor.insert_tab()

        # Character insertion
        elif isinstance(key, str) and key.isprintable():
            editor.insert_text(key)
