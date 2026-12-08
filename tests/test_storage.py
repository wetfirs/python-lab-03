import json

import pytest

from library_catalog.book import Book
from library_catalog.catalog import Catalog
from library_catalog.constants import FORMAT_VERSION
from library_catalog.errors import CorruptedFileError, UnsupportedVersionFormatError
from library_catalog.storage import load_catalog, save_catalog


def test_save_catalog(tmp_path):
    catalog = Catalog()
    catalog.add(Book("001", "Театр", "Роман", 1937, "С. Моэм", 320))
    catalog.add(Book("002", "1984", "Антиутопия", 1949, "Дж. Оруэлл", 328))
    path = tmp_path / "books.json"
    save_catalog(catalog, path)

    with open(path, "r", encoding="utf-8") as file:
        catalog_dict = json.load(file)
    book1_dict = {
        "book_id": "001",
        "title": "Театр",
        "category": "Роман",
        "year": 1937,
        "author": "С. Моэм",
        "pages": 320
    }
    assert catalog_dict["format_version"] == FORMAT_VERSION
    assert len(catalog_dict["books"]) == 2
    assert catalog_dict["books"][0] == book1_dict


def test_load_catalog(tmp_path):
    path = tmp_path / "books.json"
    catalog_dict = {
        "format_version": FORMAT_VERSION,
        "books": [
            {
                "book_id": "001",
                "title": "Театр",
                "category": "Роман",
                "year": 1937,
                "author": "С. Моэм",
                "pages": 320
            }
        ]
    }
    with open(path, "w", encoding="utf-8") as file:
        json.dump(catalog_dict, file, ensure_ascii=False)
    catalog = Catalog()
    load_catalog(catalog, path)
    assert len(catalog) == 1
    assert catalog.get("001") == Book("001", "Театр", "Роман", 1937, "С. Моэм", 320)


def test_round_trip(tmp_path):
    catalog = Catalog()
    catalog.add(Book("001", "Театр", "Роман", 1937, "С. Моэм", 320))
    catalog.add(Book("002", "1984", "Антиутопия", 1949, "Дж. Оруэлл", 328))
    path = tmp_path / "books.json"
    save_catalog(catalog, path)
    catalog_new = Catalog()
    load_catalog(catalog_new, path)
    assert list(catalog) == list(catalog_new)


def test_invalid_json(tmp_path):
    path = tmp_path / "broken.json"
    path.write_text(
        '{"format_version": ' + str(FORMAT_VERSION) + ', "books": [',
        encoding="utf-8"
    ) 
    catalog = Catalog()
    with pytest.raises(CorruptedFileError):
        load_catalog(catalog, path)
    assert len(catalog) == 0


def test_unsupported_version(tmp_path):
    path = tmp_path / "books.json"
    catalog_dict = {
            "format_version": FORMAT_VERSION + 1,
            "books": []
        }
    with open(path, "w", encoding="utf-8") as file:
        json.dump(catalog_dict, file, ensure_ascii=False)
    catalog = Catalog()
    with pytest.raises(UnsupportedVersionFormatError):
        load_catalog(catalog, path)
    assert len(catalog) == 0


@pytest.mark.parametrize("data", [
    [],
    {"books": []},
    {"format_version": FORMAT_VERSION},
    {"format_version": "1", "books": []},
    {"format_version": FORMAT_VERSION, "books": {}},
    {"format_version": FORMAT_VERSION, "books": [123]},
    {"format_version": FORMAT_VERSION, "books": [{"book_id": "001"}]}
])
def test_invalid_file_structure(tmp_path, data):
    path = tmp_path / "books.json"
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False)
    catalog = Catalog()
    with pytest.raises(CorruptedFileError):
        load_catalog(catalog, path)
    assert len(catalog) == 0


def test_atomic_load(tmp_path):
    catalog = Catalog()
    catalog.add(Book("001", "Театр", "Роман", 1937, "С. Моэм", 320))
    path = tmp_path / "books.json"
    data = {
        "format_version": FORMAT_VERSION,
        "books": [
            {
                "book_id": "002",
                "title": "1984",
                "category": "Антиутопия",
                "year": 1949,
                "author": "Дж. Оруэлл",
                "pages": 328
            },
            {
                "book_id": "003",
                "title": "Мастер и Маргарита",
                "category": "Роман",
                "year": -1967, # ошибочное значение
                "author": "М. Булгаков",
                "pages": 480
            }
        ]
    }
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False)

    with pytest.raises(CorruptedFileError):
        load_catalog(catalog, path)
    assert len(catalog) == 1
    assert "002" not in catalog
    assert catalog.get("001") == Book("001", "Театр", "Роман", 1937, "С. Моэм", 320)


def test_id_duplicate_json(tmp_path):
    path = tmp_path / "books.json"
    catalog = Catalog()
    data = {
        "format_version": FORMAT_VERSION,
        "books": [
            {
                "book_id": "001",
                "title": "1984",
                "category": "Антиутопия",
                "year": 1949,
                "author": "Дж. Оруэлл",
                "pages": 328
            },
            {
                "book_id": "001", #id двух книг совпадают
                "title": "Мастер и Маргарита",
                "category": "Роман",
                "year": 1967, 
                "author": "М. Булгаков",
                "pages": 480
            }
        ]
    }
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False)

    with pytest.raises(CorruptedFileError):
        load_catalog(catalog, path)
    assert len(catalog) == 0