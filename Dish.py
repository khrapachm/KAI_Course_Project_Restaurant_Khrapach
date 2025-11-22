import Ingredient as i

class Dish:
    def __init__(self, name: str, price: float, prep_time: int):
        self._name = name
        self._price = price
        self._prep_time = prep_time
        self._ingredients = []

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not value: 
            raise ValueError("Назва не може бути порожньою!")
        self._name = value
    
    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0: raise ValueError("Ціна не може бути мінусовою")
        self._price = value

    @property
    def prep_time(self):
        return self._prep_time

    @prep_time.setter
    def prep_time(self, value):
        self._prep_time = value

    @property
    def ingredients(self):
        return self._ingredients

    def add_ingredient(self, ingredient: i.Ingredient):
        self._ingredients.append(ingredient)

    def remove_ingredient(self, ingredient_name: str):
        self._ingredients = [i for i in self._ingredients if i.name != ingredient_name]

    def to_dict(self):
        return {
            "name": self._name,
            "price": self._price,
            "prep_time": self._prep_time,
            "ingredients": [i.to_dict() for i in self._ingredients]
        }

    def __str__(self):
        ingr_names = ", ".join([i.name for i in self._ingredients])
        return f"Страва: '{self._name}' | {self._price} грн | {self._prep_time} хв | Склад: [{ingr_names}]"