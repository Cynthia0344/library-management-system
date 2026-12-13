class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True
        
    def borrow(self):
        if self.available:
            self.available = False
            return True
        return False
    
    def return_book(self):
        self.available = True
        
    def to_dict(self):
        return{
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "available": self.available
        }
        