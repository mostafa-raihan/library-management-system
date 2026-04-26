"""Unit tests for LibraryService (src/library_service.py)."""

import unittest
from unittest.mock import MagicMock

from src.book import Book
from src.library_repository import LibraryRepository
from src.library_service import LibraryService


def make_service():
    """Helper: create a real service with a real (empty) in-memory repo."""
    repo = LibraryRepository("/unused")  # no file needed for unit tests
    return LibraryService(repo), repo


class TestAddBook(unittest.TestCase):
    """Tests for LibraryService.add_book()."""

    def test_returns_a_book(self):
        """add_book() returns the newly created Book object."""
        service, _ = make_service()
        book = service.add_book("Dune", "Frank Herbert")
        self.assertIsInstance(book, Book)

    def test_book_is_stored(self):
        """add_book() makes the book appear in get_all_books()."""
        service, _ = make_service()
        service.add_book("Dune", "Frank Herbert")
        self.assertEqual(len(service.get_all_books()), 1)

    def test_raises_for_empty_title(self):
        """add_book() raises ValueError if the title is empty."""
        service, _ = make_service()
        with self.assertRaises(ValueError):
            service.add_book("", "Frank Herbert")

    def test_raises_for_empty_author(self):
        """add_book() raises ValueError if the author is empty."""
        service, _ = make_service()
        with self.assertRaises(ValueError):
            service.add_book("Dune", "")

    def test_can_add_multiple_books(self):
        """add_book() can be called multiple times successfully."""
        service, _ = make_service()
        service.add_book("Dune", "Frank Herbert")
        service.add_book("1984", "George Orwell")
        self.assertEqual(len(service.get_all_books()), 2)


class TestRemoveBook(unittest.TestCase):
    """Tests for LibraryService.remove_book()."""

    def test_returns_true_when_removed(self):
        """remove_book() returns True when the book existed."""
        service, _ = make_service()
        service.add_book("Dune", "Frank Herbert")
        self.assertTrue(service.remove_book("Dune"))

    def test_book_is_gone_after_removal(self):
        """remove_book() actually removes the book."""
        service, _ = make_service()
        service.add_book("Dune", "Frank Herbert")
        service.remove_book("Dune")
        self.assertEqual(len(service.get_all_books()), 0)

    def test_returns_false_when_not_found(self):
        """remove_book() returns False if the title does not exist."""
        service, _ = make_service()
        self.assertFalse(service.remove_book("Nonexistent"))


class TestGetAllBooks(unittest.TestCase):
    """Tests for LibraryService.get_all_books()."""

    def test_empty_at_start(self):
        """get_all_books() returns an empty list when no books are added."""
        service, _ = make_service()
        self.assertEqual(service.get_all_books(), [])

    def test_returns_all_books(self):
        """get_all_books() returns every book that was added."""
        service, _ = make_service()
        service.add_book("A", "Author A")
        service.add_book("B", "Author B")
        titles = [b.title for b in service.get_all_books()]
        self.assertIn("A", titles)
        self.assertIn("B", titles)


class TestFindBook(unittest.TestCase):
    """Tests for LibraryService.find_book()."""

    def test_finds_existing_book(self):
        """find_book() returns the correct book."""
        service, _ = make_service()
        service.add_book("Dune", "Frank Herbert")
        book = service.find_book("Dune")
        self.assertIsNotNone(book)
        self.assertEqual(book.author, "Frank Herbert")

    def test_returns_none_if_not_found(self):
        """find_book() returns None when the book is not in the library."""
        service, _ = make_service()
        self.assertIsNone(service.find_book("Ghost Book"))


class TestLoadAndSaveDelegation(unittest.TestCase):
    """Tests that load/save are properly passed to the repository."""

    def test_load_calls_repository_load(self):
        """load_library() calls the repository's load method."""
        # MagicMock replaces the real repo so we can check it was called
        mock_repo = MagicMock(spec=LibraryRepository)
        service = LibraryService(mock_repo)
        service.load_library()
        mock_repo.load.assert_called_once()

    def test_save_calls_repository_save(self):
        """save_library() calls the repository's save method."""
        mock_repo = MagicMock(spec=LibraryRepository)
        service = LibraryService(mock_repo)
        service.save_library()
        mock_repo.save.assert_called_once()


if __name__ == "__main__":
    unittest.main()