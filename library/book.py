from datetime import date, timedelta


class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True
        self.due_date = None

    def borrow(self):
        if self.available:
            self.available = False
            self.due_date = date.today() + timedelta(days=14)
            return True
        return False

    def return_book(self):
        self.available = True
        self.due_date = None

    def calculate_fine(self, today=None):
        if self.due_date is None:
            return 0
        if today is None:
            today = date.today()
        days_late = (today - self.due_date).days
        if days_late > 0:
            return days_late * 10
        return 0

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "available": self.available,
        }