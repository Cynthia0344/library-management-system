from library.book import Book
from library.member import Member
from library.library import Library


def test_add_book():
    lib = Library()
    lib.add_book(Book("Things Fall Apart", "Chinua Achebe", "123"))
    assert len(lib.books) == 1


def test_find_book():
    lib = Library()
    lib.add_book(Book("Things Fall Apart", "Chinua Achebe", "123"))
    assert lib.find_book("123").title == "Things Fall Apart"
    assert lib.find_book("999") is None


def test_search_by_title():
    lib = Library()
    lib.add_book(Book("Things Fall Apart", "Chinua Achebe", "123"))
    assert len(lib.search_by_title("things")) == 1
    assert lib.search_by_title("xyz") == []


def test_borrow_and_return():
    lib = Library()
    lib.add_book(Book("Things Fall Apart", "Chinua Achebe", "123"))
    lib.add_member(Member("Cynthia", 1))
    assert lib.borrow_book(1, "123") is True
    assert lib.borrow_book(1, "123") is False
    assert lib.return_book(1, "123") is True


def test_unknown_member_or_book():
    lib = Library()
    lib.add_book(Book("Things Fall Apart", "Chinua Achebe", "123"))
    lib.add_member(Member("Cynthia", 1))
    assert lib.borrow_book(2, "123") is False
    assert lib.borrow_book(1, "999") is False