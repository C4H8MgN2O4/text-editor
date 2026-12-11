
from .editor import Editor
from .terminal import run_terminal


def main():
    editor = Editor("journal.md")
    run_terminal(editor)


if __name__ == "__main__":
    main()
