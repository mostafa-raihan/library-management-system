"""Unit tests for the Book class (src/book.py)."""

import unittest
from src.book import Book


class TestBookInit(unittest.TestCase):
    """Tests that Book stores its data correctly."""

    def test_stores_title_and_author(self):
        """Book keeps the title and author you give it."""
        book = Book("1984", "George Orwell")
        self.assertEqual(book.title, "1984")
        self.assertEqual(book.author, "George Orwell")


class TestBookToDict(unittest.TestCase):
    """Tests that Book can convert itself to a dictionary."""

    def test_returns_correct_dictionary(self):
        """to_dict() returns a dict with the right keys and values."""
        book = Book("Dune", "Frank Herbert")
        self.assertEqual(book.to_dict(), {"title": "Dune", "author": "Frank Herbert"})

    def test_has_title_and_author_keys(self):
        """to_dict() always contains 'title' and 'author' keys."""
        book = Book("Dune", "Frank Herbert")
        result = book.to_dict()
        self.assertIn("title", result)
        self.assertIn("author", result)


class TestBookEquality(unittest.TestCase):
    """Tests that two Books can be compared with ==."""

    def test_same_books_are_equal(self):
        """Two books with identical title and author are equal."""
        self.assertEqual(Book("A", "B"), Book("A", "B"))

    def test_different_title_not_equal(self):
        """Books with different titles are not equal."""
        self.assertNotEqual(Book("A", "B"), Book("C", "B"))

    def test_different_author_not_equal(self):
        """Books with different authors are not equal."""
        self.assertNotEqual(Book("A", "B"), Book("A", "C"))


class TestBookRepr(unittest.TestCase):
    """Tests the string representation of a Book."""

    def test_repr_shows_title_and_author(self):
        """Printing a Book shows its title and author."""
        book = Book("1984", "George Orwell")
        self.assertIn("1984", repr(book))
        self.assertIn("George Orwell", repr(book))


if __name__ == "__main__":
    unittest.main()