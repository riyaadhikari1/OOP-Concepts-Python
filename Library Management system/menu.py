from library import Library


def prompt_continue():
    choice = input("Press Enter to go back to menu or type 'exit' to quit: ").strip().lower()
    if choice == 'exit':
        print("Exiting the program.")
        return False
    return True


def main():
    lib = Library()
    filepath = "books.json"  # Path to JSON data file
    lib.load_books_from_file(filepath)

    while True:
        print("\n***Library Menu***")
        print("1. Add book")
        print("2. Remove book")
        print("3. Display books")
        print("4. Search book")
        print("5. Issue book")
        print("6. Return book")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == '1':
            lib.add_book()
        elif choice == '2':
            title = input("Enter book title to remove: ").strip()
            lib.remove_book_by_title(title)
        elif choice == '3':
            lib.display_books()
        elif choice == '4':
            title = input("Enter book title to search: ").strip()
            lib.search_book_by_title(title)
        elif choice == '5':
            title = input("Enter book title to issue: ").strip()
            lib.issue_book_by_title(title)
        elif choice == '6':
            lib.return_book_by_title()
        elif choice == '7':
            print("Saving library and exiting...")
            lib.save_books_to_file(filepath)
            break
        else:
            print("Invalid choice. Please select a number from 1 to 7.")

        if not prompt_continue():
            lib.save_books_to_file(filepath)
            break


if __name__ == "__main__":
    main()
