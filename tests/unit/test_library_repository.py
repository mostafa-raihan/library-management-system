"""Unit tests for LibraryRepository (src/library_repository.py)."""

import json
import os
import tempfile
import unittest

from src.book import Book
from src.library_repository import LibraryRepository


class TestLoad(unittest.TestCase):
    """Tests for LibraryRepository.load()."""

    def test_loads_books_from_file(self):
        """load() reads books from an existing JSON file."""
        # Create a temporary file with one book in it
        tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False)
        json.dump([{"title": "1984", "author": "George Orwell"}], tmp)
        tmp.close()

        repo = LibraryRepository(tmp.name)
        repo.load()

        books = repo.get_all()
        self.assertEqual(len(books), 1)
        self.assertEqual(books[0].title, "1984")

        os.unlink(tmp.name)  # clean up the temp file

    def test_missing_file_gives_empty_list(self):
        """load() gives an empty list if the file does not exist."""
        repo = LibraryRepository("/this/file/does/not/exist.json")
        repo.load()
        self.assertEqual(repo.get_all(), [])


class TestSave(unittest.TestCase):
    """Tests for LibraryRepository.save()."""

    def test_saves_books_to_file(self):
        """save() writes the book list to the JSON file."""
        tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False)
        json.dump([], tmp)
        tmp.close()

        repo = LibraryRepository(tmp.name)
        repo.add(Book("Dune", "Frank Herbert"))
        repo.save()

        with open(tmp.name) as f:
            data = json.load(f)

        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["title"], "Dune")

        os.unlink(tmp.name)

    def test_save_and_reload_roundtrip(self):
        """A book saved then loaded again has the same data."""
        tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False)
        json.dump([], tmp)
        tmp.close()

        repo = LibraryRepository(tmp.name)
        repo.add(Book("Dune", "Frank Herbert"))
        repo.save()

        # Simulate a fresh start — create a brand new repo pointing to same file
        fresh_repo = LibraryRepository(tmp.name)
        fresh_repo.load()

        self.assertEqual(fresh_repo.get_all()[0], Book("Dune", "Frank Herbert"))

        os.unlink(tmp.name)


class TestAddAndGetAll(unittest.TestCase):
    """Tests for add() and get_all()."""

    def test_add_increases_count(self):
        """Adding a book increases the total count by one."""
        repo = LibraryRepository("/unused")
        repo.add(Book("A", "B"))
        self.assertEqual(len(repo.get_all()), 1)

    def test_add_multiple_books(self):
        """Multiple books can be added one by one."""
        repo = LibraryRepository("/unused")
        repo.add(Book("A", "B"))
        repo.add(Book("C", "D"))
        self.assertEqual(len(repo.get_all()), 2)

    def test_get_all_returns_copy(self):
        """get_all() returns a copy — changing it doesn't affect the repo."""
        repo = LibraryRepository("/unused")
        repo.add(Book("A", "B"))
        copy = repo.get_all()
        copy.clear()
        self.assertEqual(len(repo.get_all()), 1)


class TestRemoveByTitle(unittest.TestCase):
    """Tests for remove_by_title()."""

    def setUp(self):
        """Set up a repo with two books before each test."""
        self.repo = LibraryRepository("/unused")
        self.repo.add(Book("1984", "George Orwell"))
        self.repo.add(Book("Dune", "Frank Herbert"))

    def test_remove_returns_true_when_found(self):
        """remove_by_title() returns True when the book exists."""
        self.assertTrue(self.repo.remove_by_title("1984"))

    def test_remove_reduces_count(self):
        """remove_by_title() removes the book from the list."""
        self.repo.remove_by_title("1984")
        self.assertEqual(len(self.repo.get_all()), 1)

    def test_remove_returns_false_when_not_found(self):
        """remove_by_title() returns False when the book is not there."""
        self.assertFalse(self.repo.remove_by_title("Unknown Book"))

    def test_only_matching_book_is_removed(self):
        """remove_by_title() does not affect other books."""
        self.repo.remove_by_title("1984")
        self.assertEqual(self.repo.get_all()[0].title, "Dune")


class TestFindByTitle(unittest.TestCase):
    """Tests for find_by_title()."""

    def test_finds_existing_book(self):
        """find_by_title() returns the correct book."""
        repo = LibraryRepository("/unused")
        repo.add(Book("1984", "George Orwell"))
        book = repo.find_by_title("1984")
        self.assertIsNotNone(book)
        self.assertEqual(book.author, "George Orwell")

    def test_returns_none_when_not_found(self):
        """find_by_title() returns None if the book is not in the list."""
        repo = LibraryRepository("/unused")
        self.assertIsNone(repo.find_by_title("Nonexistent"))


if __name__ == "__main__":
    unittest.main()