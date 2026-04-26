"""Module implementing the command-line interface (menu) of the library app.

This file only handles user interaction: showing menus, reading input,
and printing results. All actual logic is handled by LibraryService.
"""

from src.library_service import LibraryService


class LibraryCLI:
    """The command-line interface for the Library Management System.

    Handles the menu loop and user input. Delegates all real work
    to LibraryService so this class stays focused on the user interface.

    Attributes:
        _service (LibraryService): The service layer that does the work.
    """

    # The menu text is stored as a class constant so it is easy to find
    _MENU = (
        "\n=== Library Management System ===\n"
        "1. Show all books\n"
        "2. Add a book\n"
        "3. Remove a book\n"
        "4. Save & Exit\n"
    )

    def __init__(self, service: LibraryService) -> None:
        """Set up the CLI with the service it will use.

        Args:
            service (LibraryService): Handles all library operations.
        """
        self._service = service

    def run(self) -> None:
        """Start the menu loop.

        Loads the library, then keeps showing the menu until the user
        chooses to save and exit.
        """
        self._service.load_library()

        while True:
            print(self._MENU)
            choice = input("Enter choice (1-4): ").strip()

            if choice == "1":
                self._show_books()
            elif choice == "2":
                self._add_book()
            elif choice == "3":
                self._remove_book()
            elif choice == "4":
                self._save_and_exit()
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 4.")

    def _show_books(self) -> None:
        """Print all books to the screen in a readable format."""
        books = self._service.get_all_books()
        if not books:
            print("The library is empty.")
        else:
            print(f"\n{'#':<4} {'Title':<40} {'Author'}")
            print("-" * 60)
            for index, book in enumerate(books, start=1):
                print(f"{index:<4} {book.title:<40} {book.author}")

    def _add_book(self) -> None:
        """Ask the user for a title and author, then add the book."""
        title = input("Enter book title: ").strip()
        author = input("Enter author name: ").strip()
        try:
            book = self._service.add_book(title, author)
            print(f"Book '{book.title}' by {book.author} added successfully.")
        except ValueError as error:
            # ValueError is raised by BookFactory when input is empty
            print(f"Error: {error}")

    def _remove_book(self) -> None:
        """Ask the user for a title and remove that book."""
        title = input("Enter the title of the book to remove: ").strip()
        removed = self._service.remove_book(title)
        if removed:
            print(f"Book '{title}' removed successfully.")
        else:
            print(f"No book with the title '{title}' was found.")

    def _save_and_exit(self) -> None:
        """Save the library to disk and say goodbye."""
        self._service.save_library()
        print("Library saved. Goodbye!")