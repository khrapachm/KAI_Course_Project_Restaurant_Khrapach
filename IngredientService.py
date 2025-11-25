# business logic layer
from typing import List
import JSONRepository as jr
import Ingredient as i
from BaseService import BaseService
from Exceptions import ItemNotFoundException, ValidationException

class IngredientService(BaseService):
    def __init__(self, repository):
        super().__init__(repository) 
        self._ingredients = self._items

    def _load_data(self):
        data = self._repo.load_all()
        for item in data:
            self._items.append(i.Ingredient(item['name']))

    def get_by_name(self, name: str):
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

    def change_ingredient_name(self, old_name: str, new_name: str):  #зміна назви інгредієнта
        ing = self.get_by_name(old_name)
        try:
            self.get_by_name(new_name)
            raise ValidationException(f"Ім'я '{new_name}' вже зайняте.")
        except ItemNotFoundException:
            ing.name = new_name
            self.save_changes()