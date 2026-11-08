class CatalogError(Exception):
    '''базовое исключение'''

class InvalidBookError(CatalogError):
    '''неверная сущность'''

class DuplicateIdError(CatalogError):
    '''дубликат ID'''

class ObjectNotFoundError(CatalogError):
    '''объект не найден'''

class UnsupportedVersionFormatError(CatalogError):
    '''неподдерживаемая версия формата'''

class CorruptedFileError(CatalogError):
    '''поврежденный файл'''
