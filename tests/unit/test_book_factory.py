"""Unit tests for BookFactory (src/book_factory.py)."""

import unittest
from src.book import Book
from src.book_factory import BookFactory


class TestBookFactoryCreate(unittest.TestCase):
    """Tests for BookFactory.create()."""

    def test_returns_a_book(self):
        """create() returns a Book object."""
        book = BookFactory.create("Dune", "Frank Herbert")
        self.assertIsInstance(book, Book)

    def test_sets_title_and_author(self):
        """create() sets the correct title and author."""
        book = BookFactory.create("Dune", "Frank Herbert")
        self.assertEqual(book.title, "Dune")
        self.assertEqual(book.author, "Frank Herbert")

    def test_strips_extra_spaces_from_title(self):
        """create() removes leading/trailing spaces from the title."""
        book = BookFactory.create("  Dune  ", "Frank Herbert")
        self.assertEqual(book.title, "Dune")

    def test_strips_extra_spaces_from_author(self):
        """create() removes leading/trailing spaces from the author."""
        book = BookFactory.create("Dune", "  Frank Herbert  ")
        self.assertEqual(book.author, "Frank Herbert")

    def test_raises_error_for_empty_title(self):
        """create() raises ValueError if the title is empty."""
        with self.assertRaises(ValueError):
            BookFactory.create("", "Frank Herbert")

    def test_raises_error_for_whitespace_title(self):
        """create() raises ValueError if the title is only spaces."""
        with self.assertRaises(ValueError):
            BookFactory.create("   ", "Frank Herbert")

    def test_raises_error_for_empty_author(self):
        """create() raises ValueError if the author is empty."""
        with self.assertRaises(ValueError):
            BookFactory.create("Dune", "")

    def test_raises_error_for_whitespace_author(self):
        """create() raises ValueError if the author is only spaces."""
        with self.assertRaises(ValueError):
            BookFactory.create("Dune", "   ")


class TestBookFactoryFromDict(unittest.TestCase):
    """Tests for BookFactory.from_dict()."""

    def test_creates_book_from_dictionary(self):
        """from_dict() builds a correct Book from a dictionary."""
        data = {"title": "1984", "author": "George Orwell"}
        book = BookFactory.from_dict(data)
        self.assertEqual(book.title, "1984")
        self.assertEqual(book.author, "George Orwell")

    def test_raises_error_if_title_missing(self):
        """from_dict() raises KeyError if 'title' key is missing."""
        with self.assertRaises(KeyError):
            BookFactory.from_dict({"author": "George Orwell"})

    def test_raises_error_if_author_missing(self):
        """from_dict() raises KeyError if 'author' key is missing."""
        with self.assertRaises(KeyError):
            BookFactory.from_dict({"title": "1984"})


if __name__ == "__main__":
    unittest.main()