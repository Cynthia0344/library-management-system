from library.book import Book
from library.library import Library

lib = Library()
lib.add_book(Book("Things Fall Apart", "Chinua Achebe", "9780385474542"))
lib.save_books("books.json")

lib2 = Library()
lib2.load_books("books.json")
print(len(lib2.books))
print(lib2.find_book("9780385474542").title)