"""Module implementing the Factory design pattern for creating Book instances.

The Factory Pattern means: instead of creating objects directly, you ask
a 'factory' to create them for you. This lets you add validation in one place.
"""

from src.book import Book


class BookFactory:
    """Factory for creating validated Book instances.

    This is the Factory design pattern. All Book creation goes through
    here so validation rules live in one place.
    """

    @staticmethod
    def create(title: str, author: str) -> Book:
        """Create and return a new Book after validating the inputs.

        Args:
            title (str): The title of the book.
            author (str): The author's name.

        Returns:
            Book: A new validated Book instance.

        Raises:
            ValueError: If title or author is empty or only whitespace.
        """
        # .strip() removes spaces from the start and end of a string
        title = title.strip()
        author = author.strip()

        if not title:
            raise ValueError("Book title must not be empty.")
        if not author:
            raise ValueError("Author name must not be empty.")

        return Book(title, author)

    @staticmethod
    def from_dict(data: dict) -> Book:
        """Create a Book from a dictionary (used when loading from JSON).

        Args:
            data (dict): Must contain the keys 'title' and 'author'.

        Returns:
            Book: A new Book instance.
        """
        return BookFactory.create(data["title"], data["author"])