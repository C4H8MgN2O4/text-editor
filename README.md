# Text Editor

A lightweight, keyboard-driven terminal text editor written in Python.

Text Editor is a small writing environment designed around simplicity and straightforward interaction. It provides essential text-editing functionality without the complexity of a full IDE or feature-heavy editor.

## Features

- **Always-editable interface:** Type directly without switching between editing modes.
- **Cursor navigation:** Move through documents using the arrow keys.
- **Text selection:** Select text and work with individual or multiple lines.
- **System clipboard:** Copy, cut, and paste using the operating system clipboard.
- **Undo and redo:** Revert and restore editing operations.
- **File management:** Open existing documents and save new or modified files.
- **Status bar:** Display useful document and cursor information.
- **Keyboard-driven interface:** Access common operations through keyboard shortcuts.

## Requirements

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/)

The project uses:

- `windows-curses` for Windows terminal compatibility.
- `pyperclip` for system clipboard integration.

## Installation

Clone the repository:

```powershell
git clone https://github.com/C4H8MgN2O4/text-editor.git
cd text-editor
```

Install the project dependencies:

```powershell
uv sync
```

## Usage

Open the editor:

```powershell
uv run text-editor
```

Open a specific document:

```powershell
uv run text-editor notes.txt
```

You can also provide a full file path:

```powershell
uv run text-editor "C:\Users\YourName\Documents\notes.md"
```

If the specified document does not exist, the editor opens an empty document at that path.

## Keyboard Shortcuts

| Shortcut | Action |
| --------- | ------ |
| Arrow Keys | Move cursor |
| Enter | Insert newline |
| Tab | Insert indentation spaces |
| Backspace | Delete character before cursor |
| Delete | Delete character after cursor |
| Ctrl + K | Delete current line |
| F1 | Open help |
| Ctrl + B | Return from help |
| F2 | Save As |
| F3 | Open File |
| Ctrl + S | Save |
| Escape | Exit |
| Ctrl + Z | Undo |
| Ctrl + Y | Redo |
| F4 | Toggle selection |
| F5 | Copy selection |
| F6 | Cut selection |
| F7 | Paste |

*Note: On laptops requiring the Fn key, function-key shortcuts may need to be pressed with Fn (for example, Fn + F5).*

## Project Structure

```text
text-editor/
├── src/
│   └── text_editor/
├── tests/
├── ARCHITECTURE.md
├── LICENSE
├── README.md
├── pyproject.toml
└── uv.lock
```

For a more detailed explanation of the internal structure and design decisions, see [ARCHITECTURE.md](ARCHITECTURE.md).

## Running Tests

Run the test suite with:

```powershell
uv run pytest
```

## Design Philosophy

This project prioritizes:

- Simplicity over unnecessary complexity.
- Writing and editing over development tooling.
- Understandable code over excessive abstraction.
- Useful functionality over feature quantity.

The goal is to maintain a small, practical terminal writing environment.

## Acknowledgments

This project was developed with assistance from ChatGPT (OpenAI), which helped with implementation guidance, debugging, and documentation.

Project direction, feature requirements, design decisions, and testing were led by the project maintainer.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
