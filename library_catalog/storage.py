import json
from dataclasses import asdict

from .book import Book
from .catalog import Catalog
from .constants import FORMAT_VERSION
from .errors import (
    CorruptedFileError,
    DuplicateIdError,
    InvalidBookError,
    UnsupportedVersionFormatError,
)


def save_catalog(catalog, path):
    '''Сохраняет книги каталога в JSON-файл'''
    catalog_s = []
    for book in catalog:
        book_dict = asdict(book)
        catalog_s.append(book_dict)
    data = {
        "format_version": FORMAT_VERSION,
        "books": catalog_s
    }
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

def load_catalog(catalog, path):
    '''Загружает каталог из JSON-файла'''
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, dict) or "format_version" not in data or "books" not in data:
            raise CorruptedFileError("некорректный файл")
        if type(data["format_version"]) is not int:
            raise CorruptedFileError("версия формата должна быть целым числом")
        if data["format_version"] != FORMAT_VERSION:
            raise UnsupportedVersionFormatError("неподдерживаемый формат версии")
        if not isinstance(data["books"], list):
            raise CorruptedFileError("некорректный файл")
        temp_catalog = Catalog()
        for book_data in data["books"]:
            if not isinstance(book_data, dict):
                raise CorruptedFileError("некорректный файл")
            try:
                book = Book(**book_data)
                temp_catalog.add(book)
            except (TypeError, InvalidBookError, DuplicateIdError) as exc:
                raise CorruptedFileError("некорректные данные книги") from exc
        catalog._books = temp_catalog._books
    except json.JSONDecodeError:
        raise CorruptedFileError("некорректный файл")


            

