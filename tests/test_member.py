from library.book import Book
from library.member import Member


def test_member_can_borrow_book():
    member = Member("Cynthia", 1)
    book = Book("Book A", "Author", "1")
    assert member.borrow_book(book) is True
    assert len(member.borrowed_books) == 1


def test_member_cannot_borrow_more_than_three():
    member = Member("Cynthia", 1)
    for i in range(3):
        member.borrow_book(Book("Book", "Author", str(i)))
    fourth = Book("Book D", "Author", "4")
    assert member.borrow_book(fourth) is False
    assert fourth.available is True


def test_member_can_return_book():
    member = Member("Cynthia", 1)
    book = Book("Book A", "Author", "1")
    member.borrow_book(book)
    assert member.return_book(book) is True
    assert book.available is True
    assert len(member.borrowed_books) == 0