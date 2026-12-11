# Architecture

## Overview

This project is a lightweight, terminal-based text editor written in Python.

It is designed primarily for writing and editing plain-text documents. Its approach prioritizes simplicity, straightforward keyboard interaction, and a small, understandable codebase.

The editor uses Python's `curses` interface for terminal interaction, with additional libraries for Windows compatibility and system clipboard access.

## Design Philosophy

The project follows a few basic principles:

- **Simplicity:** Keep the application focused on writing and text editing.
- **Always editable:** Typing inserts text without requiring a separate editing mode.
- **Keyboard-driven:** Common editing and file operations are accessible through keyboard shortcuts.
- **Separation of concerns:** Document data, cursor movement, file operations, and terminal interaction are handled by separate modules.
- **Maintainability:** Prefer understandable implementations over unnecessary abstraction or complexity.

The editor is not intended to be a full IDE or a feature-heavy development environment.

## Project Structure

```text
text-editor/
├── src/
│   └── text_editor/
│       ├── __init__.py
│       ├── main.py
│       ├── buffer.py
│       ├── cursor.py
│       ├── editor.py
│       ├── terminal.py
│       └── files.py
├── tests/
│   ├── test_buffer.py
│   ├── test_cursor.py
│   └── test_editor.py
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
├── README.md
├── ARCHITECTURE.md
└── LICENSE
```

## Module Responsibilities

### `main.py`

The application's entry point.

Responsibilities:

- Parse command-line arguments.
- Determine which document to open.
- Initialize the editor.
- Start the terminal interface.

### `buffer.py`

Manages the document's contents in memory.

Responsibilities:

- Store document text as a list of lines.
- Insert and delete text.
- Split and join lines.
- Retrieve document contents.
- Track whether the document has unsaved changes.
- Restore previous document contents for undo and redo.

The buffer does not handle terminal rendering or direct file access.

### `cursor.py`

Manages the current cursor position and selection state.

Responsibilities:

- Track the cursor's row and column.
- Handle cursor movement.
- Maintain the preferred column during vertical movement.
- Track selection boundaries.
- Determine whether text is currently selected.

### `files.py`

Handles document input and output.

Responsibilities:

- Read text files.
- Create parent directories when necessary.
- Write document contents to disk.

File operations use UTF-8 encoding and Python's `pathlib` library.

### `editor.py`

Coordinates the document buffer, cursor, and editing operations.

Responsibilities:

- Coordinate text insertion and deletion.
- Handle line operations.
- Manage undo and redo history.
- Coordinate file operations.
- Handle text selection.
- Integrate system clipboard functionality.
- Maintain the current document path.

This module acts as the central connection between the editor's underlying components.

### `terminal.py`

Provides the terminal user interface using `curses`.

Responsibilities:

- Render document contents.
- Display the cursor and selection.
- Display the status bar.
- Receive keyboard input.
- Dispatch keyboard shortcuts to editor operations.
- Display help and file-operation prompts.

The terminal interface is kept separate from the underlying document and editing logic.

## Application Flow

The application follows a straightforward flow:

1. The user launches the application.
2. `main.py` processes the optional document path.
3. An `Editor` instance is initialized.
4. The document is loaded into a `Buffer`.
5. `terminal.py` starts the interactive terminal interface.
6. Keyboard input is received and translated into editor operations.
7. The editor updates the buffer and cursor.
8. The terminal refreshes to display the updated document.
9. When saved, the document is written to disk through `files.py`.

## Editing and History

Document contents are stored as lines in the buffer.

Editing operations update the buffer and mark the document as modified.

Undo and redo use snapshots of the document contents and cursor position. History is stored in stacks to support undoing and redoing editing operations.

## Clipboard Integration

The editor uses `pyperclip` to interact with the operating system clipboard.

Clipboard operations support:

- Copying selected text.
- Cutting selected text.
- Pasting clipboard contents.
- Preserving multiline text and paragraph structure.

Pasting over an active selection replaces the selected content.

## Terminal Interface

The terminal interface is implemented with `curses`, with `windows-curses` providing compatibility on Windows.

The application uses a non-modal editing approach: users can type text directly and navigate with the arrow keys.

Keyboard shortcuts provide access to common editing, clipboard, file, and history operations.

## Testing

The project uses `pytest` for testing.

Tests are organized by component:

- `test_buffer.py` tests document storage and manipulation.
- `test_cursor.py` tests cursor movement and selection.
- `test_editor.py` tests editing operations, file handling, clipboard operations, and history.

The separation between the editor logic and terminal interface allows much of the application's behavior to be tested without running the interactive terminal.

## Dependencies and Development Tools

### Application Dependencies

- **Python:** Application language.
- **windows-curses:** Windows compatibility for `curses`.
- **pyperclip:** System clipboard integration.

### Development Tools

- **uv:** Project and dependency management.
- **pytest:** Testing framework.

## Future Development

The architecture is intentionally kept small.

Additional functionality may be introduced when it serves a genuine writing or editing need. New features should preserve the project's focus on simplicity and maintainability.
