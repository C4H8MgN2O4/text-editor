import argparse

from .editor import Editor
from .terminal import run_terminal


def main():
    parser = argparse.ArgumentParser(
        description="A lightweight terminal writing editor."
    )
    parser.add_argument(
        "file",
        nargs="?",
        help="File to open or create",
    )

    args = parser.parse_args()

    editor = Editor(args.file or "untitled.txt")
    run_terminal(editor)


if __name__ == "__main__":
    main()
