import os
from library.book import Book
from library.member import Member
from library.library import Library

lib = Library()
if os.path.exists("books.json"):
    lib.load_books("books.json")
if os.path.exists("members.json"):
     lib.load_members("members.json")

while True:
    print("\n1. Add book")
    print("2. List books")
    print("3. Register member")
    print("4. Borrow book")
    print("5. Return book")
    print("6. Search by title")
    print("7. Quit")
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
        name = input("Name: ")
        member_id = int(input("Member ID: "))
        lib.add_member(Member(name, member_id))
        print("Member registered.")
    elif choice == "4":
        member_id = int(input("Member ID: "))
        isbn = input("ISBN: ")
        if lib.borrow_book(member_id, isbn):
            book = lib.find_book(isbn)
            print("Book borrowed. Due date:", book.due_date)
        else:
            print("Could not borrow.")
    elif choice == "5":
        member_id = int(input("Member ID: "))
        isbn = input("ISBN: ")
        fine = 0
        book = lib.find_book(isbn)
        if book is not None:
            fine = book.calculate_fine()
        if lib.return_book(member_id, isbn):
            print("Book returned.")
            if fine > 0:
                print("Late fine:", fine)
        else:
            print("Could not return.")
    elif choice == "6":
        text = input("Search for: ")
        for book in lib.search_by_title(text):
            print(book.title, "by", book.author)
    elif choice == "7":
        lib.save_members("members.json")
        lib.save_books("books.json")
        print("Saved. Goodbye!")
        break
    else:
        print("Invalid choice.")
        
def to_dict(self):
        isbns = []
        for book in self.borrowed_books:
            isbns.append(book.isbn)
        return {
            "name": self.name,
            "member_id": self.member_id,
            "borrowed": isbns,
        }