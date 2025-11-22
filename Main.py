import JSONRepository as jr
import IngredientService as IS
import DishService as DS
import OrderService as OS
import Console as con

def main():
    ing_repo = jr.JsonRepository("ingredients.json")
    dish_repo = jr.JsonRepository("dishes.json")
    order_repo = jr.JsonRepository("orders.json")

    ing_service = IS.IngredientService(ing_repo)
    dish_service = DS.DishService(dish_repo, ing_service)
    order_service = OS.OrderService(order_repo, dish_service)

    ui = con.Console(ing_service, dish_service, order_service)
    ui.run()

if __name__ == "__main__":
    main()