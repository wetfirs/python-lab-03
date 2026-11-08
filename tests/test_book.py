import pytest

from library_catalog.book import Book
from library_catalog.errors import InvalidBookError


def test_correct_book():
    '''тест корректной сущности book'''
    book = Book(
        "001", 
        "Преступление и наказание", 
        "Роман", 
        1866, 
        "Ф. М. Достоевский", 
        672
        )
    assert book.book_id == "001"
    assert book.title == "Преступление и наказание"
    assert book.category == "Роман"
    assert book.year == 1866
    assert book.author == "Ф. М. Достоевский"
    assert book.pages == 672


@pytest.mark.parametrize("field", ["book_id", "title", "category", "author"])
@pytest.mark.parametrize("value", ["", "   ", 123, None, []])
def test_invalid_string_fields(field, value):
    book_dict = {
        "book_id": "001",
        "title": "1984",
        "category": "Антиутопия",
        "year": 1949,
        "author": "Оруэлл",
        "pages": 328
    }
    book_dict[field] = value
    with pytest.raises(InvalidBookError):
        Book(**book_dict)


@pytest.mark.parametrize("field", ["year", "pages"])
@pytest.mark.parametrize("value", [0, -1, "100", None, True, 1.5])
def test_invalid_numeric_fields(field, value):
    book_dict = {
        "book_id": "001",
        "title": "1984",
         "category": "Антиутопия",
        "year": 1949,
        "author": "Оруэлл",
        "pages": 328
    }
    book_dict[field] = value
    with pytest.raises(InvalidBookError):
        Book(**book_dict)