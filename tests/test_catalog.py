import pytest

from library_catalog.book import Book
from library_catalog.catalog import Catalog
from library_catalog.errors import (
    DuplicateIdError,
    InvalidBookError,
    ObjectNotFoundError,
)


@pytest.fixture
def catalog():
    catalog = Catalog()
    catalog.add(Book("001", "Театр", "Роман", 1937, "С. Моэм", 320))
    catalog.add(Book("002", "1984", "Антиутопия", 1949, "Дж. Оруэлл", 328))
    catalog.add(Book("003", "Мастер и Маргарита", "Роман", 1967, "М. Булгаков", 480))
    return catalog


def test_empty_catalog():
    catalog = Catalog()
    assert len(catalog) == 0
    assert list(catalog) == []


def test_add_and_get():
    catalog = Catalog()
    book = Book("001", "Театр", "Роман", 1937, "С. Моэм", 320)
    catalog.add(book)
    assert len(catalog) == 1
    assert catalog.get("001") == book
    assert "001" in catalog
    assert "999" not in catalog


def test_invalid_add(catalog):
    invalid_books = [None, 123, "Книга", [], {}, True]
    for book in invalid_books:
        with pytest.raises(InvalidBookError):
            catalog.add(book)
    assert len(catalog) == 3


def test_invalid_get(catalog):
    invalid_ids = ["", "   ", 123, None, [], True]
    for book_id in invalid_ids:
        with pytest.raises(InvalidBookError):
            catalog.get(book_id)
    assert len(catalog) == 3


def test_duplicate_id():
    catalog = Catalog()
    book1 = Book("001", "Театр", "Роман", 1937, "С. Моэм", 320)
    book2 = Book("001", "1984", "Антиутопия", 1949, "Дж. Оруэлл", 328)
    catalog.add(book1)
    with pytest.raises(DuplicateIdError):
        catalog.add(book2)
    # проверяем, что первоначальные данные сохранены:
    assert len(catalog) == 1 
    assert catalog.get("001") == book1


def test_get_missing():
    catalog = Catalog()
    with pytest.raises(ObjectNotFoundError):
        catalog.get("999")


def test_remove(catalog):
    assert len(catalog) == 3
    catalog.remove("001")
    assert len(catalog) == 2
    assert "001" not in catalog
    with pytest.raises(ObjectNotFoundError):
        catalog.remove("001")
    assert len(catalog) == 2


def test_incorrect_remove(catalog):
    invalid_ids = ["", "   ", 123, None, [], True]
    for book_id in invalid_ids:
        with pytest.raises(InvalidBookError):
            catalog.remove(book_id)
    assert len(catalog) == 3


def test_find_by_category(catalog):
    result = catalog.find_by_category("роман")
    assert [book.book_id for book in result] == ["001", "003"]
    assert catalog.find_by_category("Ром") == []
    assert catalog.find_by_category("Фантастика") == []


def test_find_by_category_invalid_category(catalog):
    invalid_categories = ["", "   ", 123, None, [], True]
    for category in invalid_categories:
        with pytest.raises(InvalidBookError):
            catalog.find_by_category(category)
    assert len(catalog) == 3


def test_find_by_name(catalog):
    assert [book.book_id for book in catalog.find_by_name("Театр")] == ["001"]
    assert [book.book_id for book in catalog.find_by_name("те")] == ["001", "003"]
    assert [book.book_id for book in catalog.find_by_name("ТЕ")] == ["001", "003"]
    assert [book.book_id for book in catalog.find_by_name("19")] == ["002"]
    assert [book.book_id for book in catalog.find_by_name("не существует")] == []


def test_find_by_name_invalid_query(catalog):
    invalid_queries = ["", "   ", 123, None, [], True]
    for query in invalid_queries:
        with pytest.raises(InvalidBookError):
            catalog.find_by_name(query)
    assert len(catalog) == 3


def test_iteration_order(catalog):
    book2 = catalog.get("002")
    assert [book.book_id for book in catalog] == ["001", "002", "003"]
    catalog.remove("002")
    assert [book.book_id for book in catalog] == ["001", "003"]
    catalog.add(book2)
    assert [book.book_id for book in catalog] == ["001", "003", "002"]


def test_search_result_independence(catalog):
    result = catalog.find_by_category("Роман")
    result.clear()
    assert len(catalog) == 3
    assert [book.book_id for book in catalog] == ["001", "002", "003"]

    result = catalog.find_by_name("те")
    result.clear()
    assert len(catalog) == 3
    assert [book.book_id for book in catalog] == ["001", "002", "003"]