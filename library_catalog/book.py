from dataclasses import dataclass

from .errors import InvalidBookError


@dataclass(frozen=True)
class Book:
    '''Cущность книги'''
    book_id: str
    title: str
    category: str
    year: int
    author: str
    pages: int

    def __post_init__(self):
        '''Проверяет корректность полей при создании книги'''
        if not isinstance(self.book_id, str) or not self.book_id.strip():
            raise InvalidBookError("ID должен быть непустой строкой")
        if not isinstance(self.title, str) or not self.title.strip():
            raise InvalidBookError("название title должно быть непустой строкой")
        if not isinstance(self.category, str) or not self.category.strip():
            raise InvalidBookError("категория category должна быть непустой строкой")
        if type(self.year) is not int or self.year <= 0:
            raise InvalidBookError("год year должен быть положительным числом")
        if not isinstance(self.author, str) or not self.author.strip():
            raise InvalidBookError("автор author должен быть непустой строкой")
        if type(self.pages) is not int or self.pages <= 0:
            raise InvalidBookError("количество страниц pages должно быть положительным числом")