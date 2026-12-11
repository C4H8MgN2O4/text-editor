
from .buffer import Buffer
from .files import open_document, save_document


def main():
    file_path = "journal.md"

    content = open_document(file_path)

    buffer = Buffer(file_path, content)

    # Temporary demonstration
    buffer.insert(0, 0, "Hello from my text editor!")

    save_document(file_path, buffer.get_text())

    buffer.mark_saved()

    print(f"Saved changes to {file_path}")


if __name__ == "__main__":
    main()
