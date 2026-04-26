"""Entry point for the Library Management System.

Run this to start the app:
    python -m src.main
"""

from src.library_repository import LibraryRepository
from src.library_service import LibraryService
from src.library_cli import LibraryCLI


def main() -> None:
    """Wire together all layers and start the CLI."""
    repository = LibraryRepository("./resources/library.json")
    service = LibraryService(repository)
    cli = LibraryCLI(service)
    cli.run()


if __name__ == "__main__":
    main()