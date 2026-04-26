"""Module responsible for storing books and reading/writing the JSON file.

The repository's only job is to manage the list of books in memory
and save/load that list from disk. It knows nothing about menus or user input.
"""

import json
from typing import List

from src.book import Book
from src.book_factory import BookFactory


class LibraryRepository:
    """Manages the in-memory book list and the JSON file on disk.

    Attributes:
        _file_path (str): Path to the JSON file.
        _books (List[Book]): The list of books currently in memory.
    """

    def __init__(self, file_path: str = "./resources/library.json") -> None:
        """Set up the repository with the path to the JSON file.

        Args:
            file_path (str): Path to the JSON file. Has a sensible default.
        """
        self._file_path = file_path
        self._books: List[Book] = []

    def load(self) -> None:
        """Load books from the JSON file into memory.

        If the file does not exist, the book list is just set to empty.
        No crash, no error shown to the user.
        """
        try:
            with open(self._file_path, "r") as file:
                records = json.load(file)
            # Turn each dictionary from JSON into a proper Book object
            self._books = [BookFactory.from_dict(record) for record in records]
        except FileNotFoundError:
            self._books = []

    def save(self) -> None:
        """Write the current book list to the JSON file.

        Overwrites the file completely each time.
        """
        with open(self._file_path, "w") as file:
            # Turn each Book object back into a dictionary for JSON
            json.dump([book.to_dict() for book in self._books], file, indent=4)

    def get_all(self) -> List[Book]:
        """Return all books currently in memory.

        Returns:
            List[Book]: A copy of the book list.
        """
        return list(self._books)

    def add(self, book: Book) -> None:
        """Add a book to the in-memory list.

        Args:
            book (Book): The book to add.
        """
        self._books.append(book)

    def remove_by_title(self, title: str) -> bool:
        """Remove the first book whose title matches exactly.

        Args:
            title (str): The title to search for and remove.

        Returns:
            bool: True if a book was removed, False if none was found.
        """
        original_count = len(self._books)
        self._books = [book for book in self._books if book.title != title]
        return len(self._books) < original_count

    def find_by_title(self, title: str):
        """Find and return a book by its title.

        Args:
            title (str): The title to search for.

        Returns:
            Book or None: The matching book, or None if not found.
        """
        for book in self._books:
            if book.title == title:
                return book
        return None