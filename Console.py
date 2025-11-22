# presentaion layer
import sys
from Exceptions import RestaurantException

class Console:
    def __init__(self, ing_service, dish_service, order_service):
        self.ing = ing_service
        self.dish = dish_service
        self.order = order_service

    def _input_int(self, msg):
        while True:
            try:
                return int(input(msg))
            except ValueError:
                print("Введіть число!")

    def _input_float(self, msg):
        while True:
            try:
                return float(input(msg))
            except ValueError:
                print("Введіть число!")

    def run(self): # головне меню
        while True:
            print("\n===== РЕСТОРАН =====")
            print("1. Інгредієнти")
            print("2. Страви")
            print("3. Замовлення")
            print("0. Вихід")
            choice = input(">> ")

            try:
                match(choice):
                    case "1": self.menu_ing()
                    case "2": self.menu_dish()
                    case "3": self.menu_order()
                    case "4": sys.exit() 
            except RestaurantException as e:
                print(f"[!] Помилка: {e}")
            except Exception as e:
                print(f"[!] Критична помилка: {e}")

    def menu_ing(self): # меню ігредієнтів
        print("\n----- ІНГРЕДІЄНТИ -----")
        print("1. Додати")
        print("2. Список")
        print("3. Видалити")
        print("4. Змінити назву")
        choice = input(">> ")

        match (choice):
            case "1":
                name = input("Назва: ")
                self.ing.add_ingredient(name)
                print("Ок.")
            case "2":
                for i in sorted(self.ing._ingredients, key=lambda x: x.name.lower()): print(i)
            case "3":
                name = input("Назва для видалення: ")
                self.ing.delete_ingredient(name, self.dish)
                print("Видалено.")
            case "4":
                old = input("Стара назва: ")
                new = input("Нова назва: ")
                self.ing.change_ingredient_name(old, new)
                print("Змінено.")
        
    def menu_dish(self): # меню страв
        print("\n----- СТРАВИ -----")
        print("1. Список страв")
        print("2. Створити страву")
        print("3. Видалити страву")
        print("4. Додати/Видалити інгредієнт страви")
        print("5. Змінити назву/ціну страви")
        choice = input(">> ")

        match(choice):
            case "1":
                for d in self.dish.get_all(): print(d)
            case "2": 
                name = input("Назва: ")
                price = self._input_float("Ціна: ")
                time = self._input_int("Час (хв): ")
                self.dish.add_dish(name, price, time)
                print("Створено.")
            case "3":
                name = input("Назва страви: ")
                self.dish.delete_dish(name)
                print("Видалено.")
            case "4":
                print("Що хочете змінити?")
                print("1. Назву\n2. Ціну")
                choice = input(">> ")
                if choice == "1":
                    d_name = input("Назва страви: ")
                    i_name = input("Назва інгредієнта: ")
                    self.dish.add_ingredient_to_dish(d_name, i_name)
                    print("Додано.")
                elif choice == "2":
                    d_name = input("Назва страви: ")
                    i_name = input("Назва інгредієнта: ")
                    self.dish.remove_ingredient_from_dish(d_name, i_name)
                    print("Видалено.")
            case "5":
                print("Що хочете змінити?")
                print("1. Назву\n2. Ціну")
                choice = input(">> ")
                if choice == "1":
                    old_n = input("Введіть назву страви: ")
                    new_n = input("Введіть нову назву: ")
                    try:
                        self.dish.change_dish_name(old_n, new_n)
                        print("Назву успішно змінено.")
                    except Exception as e:
                        print(f"[!] Помилка: {e}")
                    
                elif choice == "2":
                    name = input("Введіть назву страви: ")
                    new_p = self._input_float("Введіть нову ціну: ")
                    try:
                        self.dish.change_dish_price(name, new_p)
                        print("Ціну оновлено.")
                    except Exception as e:
                        print(f"[!] Помилка: {e}")

    def menu_order(self): # меню замовлень
        print("\n--- ЗАМОВЛЕННЯ ---")
        print("1. Нове замовлення")
        print("2. Додати страву в замовлення")
        print("3. Список замовлень")
        print("4. Змінити стіл у замовленні")
        print("5. Видалити замовлення")
        print("6. Пошук замовлення")
        choice = input(">> ")
        match(choice):
            case "1":
                table = self._input_int("Номер столу: ")
                order = self.order.create_order(table)
                print(f"Замовлення створено! Його ID: {order.id}")
            case "2":
                oid = self._input_int("ID замовлення: ")
                dname = input("Назва страви: ")
                self.order.add_dish(oid, dname)
                print("Страву додано.")
            case "3":
                for o in self.order.get_all(): print(o)
            case "4":
                try:
                    oid = self._input_int("Введіть ID замовлення: ")
                    new_table = self._input_int("Введіть новий номер столика: ")
                
                    msg = self.order.change_table(oid, new_table)
                    print(f"Успіх: {msg}")
                except Exception as e:
                    print(f"[!] Помилка: {e}")
            case "5":
                oid = self._input_int("ID замовлення: ")
                self.order.delete_order(oid)
                print("Видалено.")
            case "6":
                print("Пошук здійснюється по: ID, номеру столу або стравам у замовленні.")
                key = input("Введіть пошуковий запит: ")
            
                results = self.order.search_order(key)
            
                if results:
                    print(f"\nЗнайдено {len(results)} замовлень:")
                    print("-" * 30)
                    for item in results:
                        print(item)
                    print("-" * 30)
                else:
                    print("\nНічого не знайдено.")
            case _:
                print("Невідома дія.")