class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []
        
    def borrow_book(self, book):
        if len(self.borrowed_books) >= 3:
            return False
        if book.borrow():
            self.borrowed_books.append(book)
            return True
        return False
        
member1 = Member("Cynthia", 1)
print(member1.name)
print(member1.borrowed_books)