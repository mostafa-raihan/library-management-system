# Library Management System

A command-line application for managing a personal book collection, written in Python.
Books are stored in a JSON file so your data persists between sessions.

## Features

- View all books in your library
- Add a new book by title and author
- Remove a book by title
- Data is automatically saved to a JSON file

## Project Structure

```
├── src/
│   ├── book.py                  # Book data model
│   ├── book_factory.py          # Factory pattern for creating books
│   ├── library_repository.py    # Handles reading and writing the JSON file
│   ├── library_service.py       # Business logic layer
│   ├── library_cli.py           # Command-line interface
│   └── main.py                  # Entry point
├── tests/
│   ├── unit/                    # Unit tests for each module
│   └── integration/             # Integration tests using real files
├── resources/
│   └── library.json             # Book data storage
└── website/
    └── index.html               # Project landing page
```

## Design Pattern

This project uses the **Factory Pattern** via `BookFactory`. Instead of creating
`Book` objects directly throughout the code, all creation goes through the factory,
which validates input and raises a clear error for blank titles or authors before
any object is constructed.

## Requirements

Python 3.10 or higher.

Install dependencies:

```bash
pip3 install -r requirements.txt
```

## Usage

Run the application:

```bash
make run
```

Or directly:

```bash
python3 -m src.main
```

You will see this menu in your terminal:

```
=== Library Management System ===
1. Show all books
2. Add a book
3. Remove a book
4. Save & Exit

Enter choice (1-4):
```

## Available Commands

```bash
make run          # Run the application
make test         # Run all tests
make testreport   # Generate HTML test report in reports/
make doc          # Generate HTML documentation in docs/
make clean        # Remove all generated files
```

## Tests

Run the full test suite:

```bash
make test
```

55 tests total — 45 unit tests and 10 integration tests, all passing.

| Type | Count | What is tested |
|---|---|---|
| Unit | 45 | `Book`, `BookFactory`, `LibraryRepository`, `LibraryService` individually |
| Integration | 10 | Full stack with real JSON files on disk |

## Architecture

Each layer has one job and only talks to the layer directly below it.

```
User input
    ↓
LibraryCLI          → menus, input, output
    ↓
LibraryService      → business logic
    ↓
BookFactory         → validates and creates Book objects
    ↓
LibraryRepository   → reads and writes the JSON file
```