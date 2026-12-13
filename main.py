from library.book import Book
from library.member import Member
from library.library import Library

lib = Library()
lib.add_book(Book("Things Fall Apart", "Chinua Achebe", "9780385474542"))
lib.add_member(Member("Cynthia", 1))

print(lib.borrow_book(1, "9780385474542"))
print(lib.borrow_book(1, "9780385474542"))
print(lib.borrow_book(2, "9780385474542"))
print(lib.return_book(1, "9780385474542"))
    