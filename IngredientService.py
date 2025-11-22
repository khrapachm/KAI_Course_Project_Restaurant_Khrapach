# business logic layer
from typing import List
import JSONRepository as jr
import Ingredient as i
from Exceptions import ItemNotFoundException, ValidationException

class IngredientService:
    def __init__(self, repository):
        self._repo = repository
        self._ingredients = []
        self._load_data()

    def _load_data(self): # завантаження з файлу
        data = self._repo.load_all()
        for item in data:
            self._ingredients.append(i.Ingredient(item['name']))

    def save_changes(self): # збереження змін у файл
        self._repo.save_all([i.to_dict() for i in self._ingredients])

    def get_by_name(self, name: str): # пошук за назвою
        search_name = name.strip().lower()
        for ing in self._ingredients:
            if ing.name.lower() == search_name:
                return ing
        raise ItemNotFoundException(f"Інгредієнт '{name}' не знайдено.")

    def add_ingredient(self, name: str): #додавання інгредієнта
        try:
            self.get_by_name(name)
            raise ValidationException(f"Інгредієнт '{name}' вже існує!")
        except ItemNotFoundException:
            self._ingredients.append(i.Ingredient(name))
            self.save_changes()

    def delete_ingredient(self, name: str, dish_service): #видалення інгредієнта
        ing = self.get_by_name(name)
        if dish_service.is_ingredient_used(ing.name):
            raise ValidationException(f"Не можна видалити '{name}', бо він є у складі страв.")
        
        self._ingredients.remove(ing)
        self.save_changes()

    def change_ingredient_name(self, old_name: str, new_name: str): 
        ing = self.get_by_name(old_name)
        try:
            self.get_by_name(new_name)
            raise ValidationException(f"Ім'я '{new_name}' вже зайняте.")
        except ItemNotFoundException:
            ing.name = new_name
            self.save_changes()