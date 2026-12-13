import os
from library.book import Book
from library.library import Library

lib = Library()
if os.path.exists("books.json"):
    lib.load_books("books.json")

while True:
    print("\n1. Add book")
    print("2. List books")
    print("3. Quit")
    choice = input("Choose: ")

    if choice == "1":
        title = input("Title: ")
        author = input("Author: ")
        isbn = input("ISBN: ")
        lib.add_book(Book(title, author, isbn))
        print("Book added.")
    elif choice == "2":
        for book in lib.books.values():
            print(book.title, "by", book.author)
    elif choice == "3":
        lib.save_books("books.json")
        print("Saved. Goodbye!")
        break
    else:
        print("Invalid choice.")