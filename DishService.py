# business logic layer
import Dish as d
from BaseService import BaseService
from Exceptions import ItemNotFoundException, ValidationException

class DishService(BaseService):
    def __init__(self, repository, ingredient_service):
        self._ing_service = ingredient_service
        super().__init__(repository)
        self._dishes = self._items

    def _load_data(self):
        data = self._repo.load_all()
        for item in data:
            dish = d.Dish(item['name'], item['price'], item['prep_time'])
            for ing_data in item['ingredients']:
                try:
                    real_ing = self._ing_service.get_by_name(ing_data['name'])
                    dish.add_ingredient(real_ing)
                except ItemNotFoundException:
                    pass
            self._items.append(dish)

    def get_by_name(self, name: str): #пошук за назвою
        search = name.strip().lower()
        for d in self._dishes:
            if d.name.lower() == search:
                return d
        raise ItemNotFoundException(f"Страву '{name}' не знайдено.")

    def add_dish(self, name: str, price: float, time: int): # додавання страви
        try:
            self.get_by_name(name)
            raise ValidationException(f"Страва '{name}' вже існує!")
        except ItemNotFoundException:
            self._dishes.append(d.Dish(name, price, time))
            self.save_changes()

    def delete_dish(self, name: str): #видалення страви
        dish = self.get_by_name(name)
        self._dishes.remove(dish)
        self.save_changes()

    def add_ingredient_to_dish(self, dish_name: str, ing_name: str): # додавання інгредієнтів до страви
        dish = self.get_by_name(dish_name)
        ing = self._ing_service.get_by_name(ing_name)

        for i in dish.ingredients:
            if i.name.lower() == ing.name.lower():
                raise ValidationException("Цей інгредієнт вже є у страві.")
        
        dish.add_ingredient(ing)
        self.save_changes()

    def remove_ingredient_from_dish(self, dish_name: str, ing_name: str): # видалення інгредієнтів зі страви
        dish = self.get_by_name(dish_name)
        dish.remove_ingredient(ing_name)
        self.save_changes()

    def change_dish_name(self, old_name: str, new_name: str): # зміна назви страви
        dish = self.get_by_name(old_name)
        
        cleaned_new_name = new_name.strip()
        if not cleaned_new_name:
            raise ValidationException("Нова назва не може бути порожньою!")

        try:
            existing_dish = self.get_by_name(cleaned_new_name)
            if existing_dish != dish:
                raise ValidationException(f"Назва '{cleaned_new_name}' вже зайнята іншою стравою.")
        except ItemNotFoundException:
            pass
        dish.name = cleaned_new_name
        self.save_changes()

    def change_dish_price(self, dish_name: str, new_price: float): # зміна ціни страви

        dish = self.get_by_name(dish_name)
        
        if new_price < 0:
            raise ValidationException("Ціна не може бути від'ємною!")
            
        dish.price = new_price
        self.save_changes()

    def update_dish_details(self, dish_name: str, price=None, time=None):
        dish = self.get_by_name(dish_name)
        if price is not None: dish.price = price
        if time is not None: dish.prep_time = time
        self.save_changes()

    def is_ingredient_used(self, ing_name: str) -> bool: # перевірка на наявність інгредієнта в доданій страві (IngredientService)
        check_name = ing_name.lower()
        for dish in self._dishes:
            for ing in dish.ingredients:
                if ing.name.lower() == check_name:
                    return True
        return False
    
    def get_all(self):
        return self._dishes