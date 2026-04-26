"""Module containing the business logic of the library application.

The service layer sits between the user interface (CLI) and the data
storage (repository). It coordinates operations and delegates the details
to the right place.
"""

from typing import List

from src.book import Book
from src.book_factory import BookFactory
from src.library_repository import LibraryRepository


class LibraryService:
    """Provides high-level library operations like add, remove, and list.

    This class is the go-between: the CLI calls it, and it calls the
    repository. Neither layer needs to know about the other's details.

    Attributes:
        _repository (LibraryRepository): The data store this service uses.
    """

    def __init__(self, repository: LibraryRepository) -> None:
        """Set up the service with a repository to use.

        Args:
            repository (LibraryRepository): Where books are stored.
        """
        self._repository = repository

    def load_library(self) -> None:
        """Load books from the file into memory."""
        self._repository.load()

    def save_library(self) -> None:
        """Save the current book list to the file."""
        self._repository.save()

    def get_all_books(self) -> List[Book]:
        """Get all books in the library.

        Returns:
            List[Book]: All books, or an empty list if none exist.
        """
        return self._repository.get_all()

    def add_book(self, title: str, author: str) -> Book:
        """Create a new book and add it to the library.

        Uses BookFactory to validate the title and author first.

        Args:
            title (str): The book title.
            author (str): The author name.

        Returns:
            Book: The newly created book.

        Raises:
            ValueError: If title or author is empty.
        """
        book = BookFactory.create(title, author)
        self._repository.add(book)
        return book

    def remove_book(self, title: str) -> bool:
        """Remove a book from the library by its title.

        Args:
            title (str): The title of the book to remove.

        Returns:
            bool: True if removed successfully, False if not found.
        """
        return self._repository.remove_by_title(title)

    def find_book(self, title: str):
        """Find a book by its title.

        Args:
            title (str): The title to search for.

        Returns:
            Book or None: The book if found, otherwise None.
        """
        return self._repository.find_by_title(title)