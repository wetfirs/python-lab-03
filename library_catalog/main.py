from .book import Book
from .catalog import Catalog
from .storage import load_catalog, save_catalog


def main():
    '''Демонстрация основных возможностей каталога книг'''
    catalog = Catalog()
    book1 = Book("001", "1984", "Антиутопия", 1949, "Дж. Оруэлл", 328)
    book2 = Book("002", "Театр", "Роман", 1937, "С. Моэм", 320)

    catalog.add(book1)
    catalog.add(book2)
    print("Добавлены 2 книги")

    print("\nКниги в каталоге:")
    for book in catalog:
        print(f'{book.book_id}: "{book.title}" - {book.author}')

    print("\nПоиск по ID 001:")
    print(catalog.get("001").title)

    print('\nПоиск по категории "Роман":')
    for book in catalog.find_by_category("Роман"):
        print(book.title)

    print('\nПоиск по названию "те":')
    for book in catalog.find_by_name("те"):
        print(book.title)

    print(f"\nКоличество книг: {len(catalog)}")
    print(f"Книга 001 существует: {'001' in catalog}")

    save_catalog(catalog, "books.json")
    print("\nКаталог сохранен в books.json")

    new_catalog = Catalog()
    load_catalog(new_catalog, "books.json")
    print("\nКниги после загрузки из JSON:")
    for book in new_catalog:
        print(f'{book.book_id}: "{book.title}" - {book.author}')

    catalog.remove("002")
    print("\nУдалена книга с ID 002")
    print(f"Книга 002 существует: {'002' in catalog}")


if __name__ == "__main__":
    main()