from library.book import Book
from library.library import Library

lib = Library()
book1 = Book("Things Fall Apart", "Chinua Achebe", "9780385474542")
lib.add_book(book1)
print(len(lib.books))