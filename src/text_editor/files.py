
from pathlib import Path

def open_document(file_path):
    path = Path(file_path)

    if not path.exists():
        return ""

    if not path.is_file():
        raise IsADirectoryError(path)

    return path.read_text(encoding="utf-8")


def save_document(file_path, content):
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
