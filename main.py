from library.book import Book
from library.member import Member

book1 = Book("Things Fall Apart", "Chinua Achebe", "9780385474542")
member1 = Member("Cynthia", 1)

print(member1.borrow_book(book1))
print(member1.borrow_book(book1))
print(len(member1.borrowed_books))
print(member1.return_book(book1))
print(len(member1.borrowed_books))
print(book1.available)