"""Integration tests for the Library Management System.

These tests check that all layers work together correctly with a real
JSON file on disk. We use temporary files so the real library.json
is never touched during testing.
"""

import json
import os
import tempfile
import unittest

from src.library_repository import LibraryRepository
from src.library_service import LibraryService


def make_service_with_file(initial_books=None):
    """Helper: create a service backed by a real temporary JSON file.

    Args:
        initial_books: A list of book dicts to start the file with.
                       Defaults to an empty list.

    Returns:
        A tuple of (LibraryService, temp_file_path).
    """
    tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False)
    json.dump(initial_books or [], tmp)
    tmp.close()
    repo = LibraryRepository(tmp.name)
    service = LibraryService(repo)
    return service, tmp.name


class TestAddAndSave(unittest.TestCase):
    """Check that adding a book and saving it persists to disk."""

    def setUp(self):
        self.service, self.path = make_service_with_file()
        self.service.load_library()

    def tearDown(self):
        os.unlink(self.path)  # delete temp file after each test

    def test_added_book_survives_reload(self):
        """A book added and saved is still there after a fresh load."""
        self.service.add_book("Dune", "Frank Herbert")
        self.service.save_library()

        # Simulate the app being restarted
        fresh_service = LibraryService(LibraryRepository(self.path))
        fresh_service.load_library()

        books = fresh_service.get_all_books()
        self.assertEqual(len(books), 1)
        self.assertEqual(books[0].title, "Dune")

    def test_multiple_books_survive_reload(self):
        """Multiple added books all survive a save/reload cycle."""
        self.service.add_book("Dune", "Frank Herbert")
        self.service.add_book("1984", "George Orwell")
        self.service.save_library()

        fresh_service = LibraryService(LibraryRepository(self.path))
        fresh_service.load_library()

        titles = {b.title for b in fresh_service.get_all_books()}
        self.assertIn("Dune", titles)
        self.assertIn("1984", titles)


class TestRemoveAndSave(unittest.TestCase):
    """Check that removing a book and saving it removes it from disk."""

    def setUp(self):
        initial = [
            {"title": "Dune", "author": "Frank Herbert"},
            {"title": "1984", "author": "George Orwell"},
        ]
        self.service, self.path = make_service_with_file(initial)
        self.service.load_library()

    def tearDown(self):
        os.unlink(self.path)

    def test_removed_book_is_gone_after_reload(self):
        """A removed book is absent after saving and reloading."""
        self.service.remove_book("Dune")
        self.service.save_library()

        fresh_service = LibraryService(LibraryRepository(self.path))
        fresh_service.load_library()

        titles = [b.title for b in fresh_service.get_all_books()]
        self.assertNotIn("Dune", titles)
        self.assertIn("1984", titles)

    def test_removing_missing_book_does_not_break_file(self):
        """Trying to remove a non-existent book leaves all data intact."""
        self.service.remove_book("This Book Does Not Exist")
        self.service.save_library()

        fresh_service = LibraryService(LibraryRepository(self.path))
        fresh_service.load_library()

        self.assertEqual(len(fresh_service.get_all_books()), 2)


class TestLoadExistingFile(unittest.TestCase):
    """Check that loading an existing file works correctly."""

    def setUp(self):
        initial = [
            {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald"},
            {"title": "To Kill a Mockingbird", "author": "Harper Lee"},
        ]
        self.service, self.path = make_service_with_file(initial)

    def tearDown(self):
        os.unlink(self.path)

    def test_loads_correct_number_of_books(self):
        """load_library() reads all books from an existing file."""
        self.service.load_library()
        self.assertEqual(len(self.service.get_all_books()), 2)

    def test_loaded_book_has_correct_data(self):
        """Each loaded book has the right title and author."""
        self.service.load_library()
        book = self.service.find_book("The Great Gatsby")
        self.assertIsNotNone(book)
        self.assertEqual(book.author, "F. Scott Fitzgerald")


class TestMissingFile(unittest.TestCase):
    """Check that a missing JSON file is handled gracefully."""

    def test_missing_file_does_not_crash(self):
        """load_library() does not raise an error if the file is missing."""
        service = LibraryService(LibraryRepository("/tmp/does_not_exist.json"))
        service.load_library()  # should not raise
        self.assertEqual(service.get_all_books(), [])


class TestValidation(unittest.TestCase):
    """Check that invalid input is rejected end-to-end."""

    def setUp(self):
        self.service, self.path = make_service_with_file()
        self.service.load_library()

    def tearDown(self):
        os.unlink(self.path)

    def test_empty_title_raises_error(self):
        """add_book() raises ValueError for an empty title."""
        with self.assertRaises(ValueError):
            self.service.add_book("", "Some Author")

    def test_empty_author_raises_error(self):
        """add_book() raises ValueError for an empty author."""
        with self.assertRaises(ValueError):
            self.service.add_book("Some Title", "")

    def test_invalid_book_is_never_stored(self):
        """A book rejected by validation is not added to the library."""
        try:
            self.service.add_book("", "Author")
        except ValueError:
            pass
        self.assertEqual(len(self.service.get_all_books()), 0)


if __name__ == "__main__":
    unittest.main()