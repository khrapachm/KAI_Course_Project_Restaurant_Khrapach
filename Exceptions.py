class RestaurantException(Exception):
    def __init__(self, message="Виникла помилка у системі ресторану"):
        self.message = message
        super().__init__(self.message)

class ItemNotFoundException(RestaurantException):
    def __init__(self, message="Об'єкт не знайдено"):
        super().__init__(message)

class DependencyException(RestaurantException):
    def __init__(self, message="Неможливо виконати дію через існуючі зв'язки"):
        super().__init__(message)

class ValidationException(RestaurantException):
    def __init__(self, message="Введені дані некоректні"):
        super().__init__(message)