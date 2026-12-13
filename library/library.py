from library.book import Book
from library.member import Member


class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

    def add_book(self, book):
        self.books[book.isbn] = book
        
    def add_member(self, member):
        self.members[member.member_id] = member

    def find_book(self, isbn):
        return self.books.get(isbn)

    def search_by_title(self, text):
        results = []
        for book in self.books.values():
            if text.lower() in book.title.lower():
                results.append(book)
        return results