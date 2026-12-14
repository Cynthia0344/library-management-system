from datetime import date, timedelta
from library.book import Book


def test_new_book_is_available():
    book = Book("Things Fall Apart", "Chinua Achebe", "123")
    assert book.available is True


def test_borrow_book():
    book = Book("Things Fall Apart", "Chinua Achebe", "123")
    assert book.borrow() is True
    assert book.available is False


def test_cannot_borrow_twice():
    book = Book("Things Fall Apart", "Chinua Achebe", "123")
    book.borrow()
    assert book.borrow() is False
    
def test_fine_for_late_book():
    book = Book("Things Fall Apart", "Chinua Achebe", "123")
    book.borrow()
    pretend_today = date.today() + timedelta(days=17)
    assert book.calculate_fine(pretend_today) == 30


def test_no_fine_when_on_time():
    book = Book("Things Fall Apart", "Chinua Achebe", "123")
    book.borrow()
    pretend_today = date.today() + timedelta(days=10)
    assert book.calculate_fine(pretend_today) == 0