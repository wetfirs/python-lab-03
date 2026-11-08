from .book import Book
from .errors import DuplicateIdError, InvalidBookError, ObjectNotFoundError


class Catalog:
    def __init__(self):
        self._books = {}

    def add(self, book):
        if not isinstance(book, Book):
            raise InvalidBookError(f"{book} должен быть экземпляром класса Book")
        book_id = book.book_id
        if book_id in self._books:
            raise DuplicateIdError(f"дублирование ID {book_id}")
        self._books[book_id] = book

    def get(self, book_id):
        if not isinstance(book_id, str) or not book_id.strip():
            raise InvalidBookError("ID должен быть непустой строкой")
        if book_id not in self._books:
            raise ObjectNotFoundError(f"книга с ID {book_id} не найдена")
        return self._books[book_id]

    def remove(self, book_id):
        if not isinstance(book_id, str) or not book_id.strip():
            raise InvalidBookError("ID должен быть непустой строкой")
        if book_id not in self._books:
            raise ObjectNotFoundError(f"книга с ID {book_id} не найдена")
        del self._books[book_id]

    def find_by_category(self, category):
        if not isinstance(category, str) or not category.strip():
            raise InvalidBookError("категория category должна быть непустой строкой")
        category = category.casefold()
        matching_books = []
        for book in self._books.values():
            if book.category.casefold() == category:
                matching_books.append(book)
        return matching_books

    def find_by_name(self, query):
        if not isinstance(query, str) or not query.strip():
            raise InvalidBookError("query должен быть непустой строкой")
        query = query.casefold()
        matching_books = []
        for book in self._books.values():
            if query in book.title.casefold():
                matching_books.append(book)
        return matching_books

    def __len__(self):
        return len(self._books)

    def __iter__(self):
        return iter(self._books.values())

    def __contains__(self, book_id):
        return book_id in self._books


        
