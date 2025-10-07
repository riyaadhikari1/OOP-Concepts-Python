import json
import os


class Library:
    def __init__(self):
        self.books_list = []

    def load_books_from_file(self, filepath):
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as bk:
                try:
                    self.books_list = json.load(bk)
                except json.JSONDecodeError:
                    print(f"Error: The file {filepath} contains invalid JSON.")
                    self.books_list = []
        else:
            print(f"Warning: {filepath} does not exist. Starting with an empty library.")
            self.books_list = []
        print("Number of books loaded:", len(self.books_list))

    def save_books_to_file(self, filepath):
        with open(filepath, 'w', encoding='utf-8') as bk:
            json.dump(self.books_list, bk, indent=4)

    def add_book(self):
        print("Enter book details to add:")
        title = input("Enter book title: ").strip()
        # Check if book exists
        if any(book["title"].lower() == title.lower() for book in self.books_list):
            print(f"Book '{title}' already exists in the library.")
            return

        author = input("Enter book author: ").strip()
        while True:
            try:
                year = int(input("Enter publication year: ").strip())
                break
            except ValueError:
                print("Invalid input. Please enter a valid integer for year.")
        country = input("Enter country: ").strip()
        language = input("Enter language: ").strip()

        book = {
            "title": title,
            "author": author,
            "year": year,
            "country": country,
            "language": language
        }

        self.books_list.append(book)
        print(f"Book '{title}' added to the library.")

    def display_books(self):
        if not self.books_list:
            print("No books available in the library.")
            return
        print("Books available in the library:")
        for book in self.books_list:
            print(json.dumps(book, indent=4))
            print(f"Status: {'Issued' if book.get('issued', False) else 'Available'}\n")

    def remove_book_by_title(self, title):
        for book in self.books_list:
            if book["title"].lower() == title.lower():
                self.books_list.remove(book)
                print(f"Book '{title}' removed from the library.")
                return
        print(f"Book '{title}' not found in the library.")

    def search_book_by_title(self, title):
        for book in self.books_list:
            if book["title"].lower() == title.lower():
                print("Book found:")
                print(json.dumps(book, indent=4))
                return
        print(f"Book '{title}' not found.")

    def issue_book_by_title(self, title):
        for book in self.books_list:
            if book["title"].lower() == title.lower():
                if book.get("issued", False):
                    print(f"Book '{title}' is already issued.")
                    return
                book["issued"] = True
                print(f"Book '{title}' has been issued.")
                return
        print(f"Book '{title}' is not available for issue.")

    def return_book_by_title(self):
        print("Enter book details to return:")
        title = input("Enter book title: ").strip()
        author = input("Enter book author: ").strip()
        while True:
            try:
                year = int(input("Enter publication year: ").strip())
                break
            except ValueError:
                print("Invalid input. Please enter a valid integer for year.")
        country = input("Enter country: ").strip()
        language = input("Enter language: ").strip()

        for book in self.books_list:
            if book["title"].lower() == title.lower():
                if not book.get("issued", False):
                    print(f"Book '{title}' is not currently issued.")
                    return
                book.pop("issued", None)
                print(f"Book '{title}' returned to the library.")
                return
        print(f"Book '{title}' not found in the library.")
