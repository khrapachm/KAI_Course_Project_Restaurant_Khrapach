# business logic layer
import Order as o
from Exceptions import ItemNotFoundException, ValidationException

class OrderService:
    def __init__(self, repository, dish_service):
        self._repo = repository
        self._dish_service = dish_service
        self._orders = []
        self._load_data()
        if self._orders:
            self._next_id = max(o.id for o in self._orders) + 1
        else:
            self._next_id = 1

    def _load_data(self):
        data = self._repo.load_all()
        for item in data:
            order = o.Order(item['id'], item['table_number'])
            order.total_price = item['total_price']
            for dish_data in item['items']:
                try:
                    real_dish = self._dish_service.get_by_name(dish_data['name'])
                    order.add_dish(real_dish)
                except ItemNotFoundException:
                    pass
            self._orders.append(order)

    def save_changes(self):
        self._repo.save_all([o.to_dict() for o in self._orders])

    def create_order(self, table_num: int):
        order = o.Order(self._next_id, table_num)
        self._orders.append(order)
        self._next_id += 1
        self.save_changes()
        return order

    def get_order(self, order_id: int):
        for o in self._orders:
            if o.id == order_id:
                return o
        raise ItemNotFoundException(f"Замовлення #{order_id} не знайдено.")

    def add_dish(self, order_id: int, dish_name: str):
        order = self.get_by_id(order_id)
        dish = self._dish_service.get_by_name(dish_name)
        order.add_dish(dish)
        self.save_changes()

    def delete_order(self, order_id: int):
        order = self.get_by_id(order_id)
        self._orders.remove(order)
        self.save_changes()
    
    def get_all(self):
        return self._orders
    
    def change_table(self, order_id: int, new_table_number: int):
        if new_table_number <= 0:
            raise ValidationException("Номер столика має бути додатнім числом!")

        order = self.get_order(order_id)
        
        old_table = order.table_number
        order.table_number = new_table_number
        
        self.save_changes()
        return f"Замовлення #{order_id}: стіл змінено з {old_table} на {new_table_number}"

    def search_order(self, keyword: str):
        results = []
        search_key = keyword.strip().lower()

        for order in self._orders:
            match_id = search_key in str(order.id)
            match_table = search_key in str(order.table_number)
            
            match_dish = any(search_key in dish.name.lower() for dish in order.items)

            if match_id or match_table or match_dish:
                results.append(order)
        
        return results