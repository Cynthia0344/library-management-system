import json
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
    
    def borrow_book(self, member_id, isbn):
        member = self.members.get(member_id)
        book = self.find_book(isbn)
        if member is None or book is None:
            return False
        return member.borrow_book(book)
    def return_book(self, member_id, isbn):
        member = self.members.get(member_id)
        book = self.find_book(isbn)
        if member is None or book is None:
            return False
        return member.return_book(book)
    def save_books(self, filename):
        data = []
        for book in self.books.values():
            data.append(book.to_dict())
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)

    def load_books(self, filename):
        with open(filename, "r") as f:
            data = json.load(f)
        for item in data:
            book = Book(item["title"], item["author"], item["isbn"])
            book.available = item["available"]
            self.add_book(book)
            
    def save_members(self, filename):
        data = []
        for member in self.members.values():
            data.append(member.to_dict())
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)

    def load_members(self, filename):
        with open(filename, "r") as f:
            data = json.load(f)
        for item in data:
            member = Member(item["name"], item["member_id"])
            for isbn in item["borrowed"]:
                book = self.find_book(isbn)
                if book is not None:
                    member.borrowed_books.append(book)
            self.add_member(member)