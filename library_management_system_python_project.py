# Library Management System in Python
# Beginner-Friendly Technical Project

books = {}


def add_book():
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    books[book_id] = {
        "title": title,
        "author": author,
        "issued": False
    }

    print("Book added successfully!\n")



def view_books():
    if not books:
        print("No books available.\n")
        return

    print("\nLibrary Books")
    print("----------------------")

    for book_id, details in books.items():
        status = "Issued" if details["issued"] else "Available"

        print(f"Book ID : {book_id}")
        print(f"Title   : {details['title']}")
        print(f"Author  : {details['author']}")
        print(f"Status  : {status}")
        print("----------------------")



def issue_book():
    book_id = input("Enter Book ID to issue: ")

    if book_id in books:
        if not books[book_id]["issued"]:
            books[book_id]["issued"] = True
            print("Book issued successfully!\n")
        else:
            print("Book is already issued.\n")
    else:
        print("Book not found.\n")



def return_book():
    book_id = input("Enter Book ID to return: ")

    if book_id in books:
        if books[book_id]["issued"]:
            books[book_id]["issued"] = False
            print("Book returned successfully!\n")
        else:
            print("This book was not issued.\n")
    else:
        print("Book not found.\n")



def delete_book():
    book_id = input("Enter Book ID to delete: ")

    if book_id in books:
        del books[book_id]
        print("Book deleted successfully!\n")
    else:
        print("Book not found.\n")



def search_book():
    title = input("Enter book title to search: ").lower()

    found = False

    for book_id, details in books.items():
        if title in details['title'].lower():
            print("\nBook Found")
            print("----------------------")
            print(f"Book ID : {book_id}")
            print(f"Title   : {details['title']}")
            print(f"Author  : {details['author']}")
            found = True

    if not found:
        print("Book not found.\n")



def menu():
    while True:
        print("\n===== Library Management System =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Delete Book")
        print("6. Search Book")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_book()

        elif choice == '2':
            view_books()

        elif choice == '3':
            issue_book()

        elif choice == '4':
            return_book()

        elif choice == '5':
            delete_book()

        elif choice == '6':
            search_book()

        elif choice == '7':
            print("Thank you for using Library Management System!")
            break

        else:
            print("Invalid choice! Please try again.\n")


# Run Program
menu()
