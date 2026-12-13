class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []
        
member1 = Member("Cynthia", 1)
print(member1.name)
print(member1.borrowed_books)