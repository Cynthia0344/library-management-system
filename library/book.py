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
        
book1 = Book("Things Fall Apart", "Chinua Achebe", "9780385474542")
print(book1.borrow())
print(book1.borrow())
book1.return_book()
print(book1.available)