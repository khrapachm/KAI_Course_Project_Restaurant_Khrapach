import Dish as d

class Order:
    def __init__(self, id: int, table_number: int):
        self._id = id
        self._table_number = table_number
        self._items = []
        self._total_price = 0.0

    @property
    def id(self):
        return self._id

    @property
    def table_number(self):
        return self._table_number

    @table_number.setter
    def table_number(self, value):
        self._table_number = value

    @property
    def total_price(self):
        return self._total_price
    
    @total_price.setter
    def total_price(self, value):
        self._total_price = value

    @property
    def items(self):
        return self._items

    def add_dish(self, dish: d.Dish):
        self._items.append(dish)
        self._recalculate_total()

    def remove_dish(self, dish_index: int):
        if 0 <= dish_index < len(self._items):
            self._items.pop(dish_index)
            self._recalculate_total()

    def _recalculate_total(self):
        self._total_price = sum(dish.price for dish in self._items)

    def to_dict(self):
        return {
            "id": self._id,
            "table_number": self._table_number,
            "total_price": self._total_price,
            "items": [d.to_dict() for d in self._items]
        }

    def __str__(self):
        dishes_str = ", ".join([d.name for d in self._items])
        return f"Замовлення #{self._id} | Стіл: {self._table_number} | Сума: {self._total_price} грн | Страви: [{dishes_str}]"