"""Module defining the Book data model."""


class Book:
    """Represents a single book in the library.

    Attributes:
        title (str): The title of the book.
        author (str): The author of the book.
    """

    def __init__(self, title: str, author: str) -> None:
        """Initialise a Book instance.

        Args:
            title (str): The title of the book.
            author (str): The name of the author.
        """
        self.title = title
        self.author = author

    def to_dict(self) -> dict:
        """Convert the book to a dictionary so it can be saved as JSON.

        Returns:
            dict: A dictionary with keys 'title' and 'author'.
        """
        return {"title": self.title, "author": self.author}

    def __repr__(self) -> str:
        """Return a readable string when you print a Book object.

        Returns:
            str: A string showing the book's title and author.
        """
        return f"Book(title={self.title!r}, author={self.author!r})"

    def __eq__(self, other: object) -> bool:
        """Check if two Book objects are equal (same title and author).

        Args:
            other (object): The other object to compare to.

        Returns:
            bool: True if both title and author match, False otherwise.
        """
        if not isinstance(other, Book):
            return NotImplemented
        return self.title == other.title and self.author == other.author