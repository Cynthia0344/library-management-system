class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True
        
book1 = Book("Things Fall Apart", "Chinua Achebe", "9780385474542")
print(book1.title)
print(book1.available)