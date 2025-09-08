class Beverage:
    def __init__(self, name, ingredients):
        self.name = name
        self.ingredients = ingredients


class Ingredient:
    def __init__(self, name, quantity):
        self.name = name
        self.quantity = quantity


class InventoryManager:
    _instance = None

    def __init__(self):
        if InventoryManager._instance:
            raise Exception("Use get_instance()")
        self.stock = {}

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = InventoryManager()
        return cls._instance

    def add_ingredient(self, name, qty):
        self.stock[name] = self.stock.get(name, 0) + qty

    def consume(self, ingredients):
        for ing in ingredients:
            if self.stock.get(ing.name, 0) < ing.quantity:
                raise Exception(f"{ing.name} not available")
        for ing in ingredients:
            self.stock[ing.name] -= ing.quantity

class BeverageFactory:
    @staticmethod
    def create_beverage(beverage_type):
        if beverage_type == "espresso":
            return Beverage("Espresso", [Ingredient("water", 50), Ingredient("coffee", 18)])
        elif beverage_type == "latte":
            return Beverage("Latte", [Ingredient("milk", 100), Ingredient("coffee", 18), Ingredient("water", 30)])
        raise Exception("Unknown beverage")


class CoffeeMachine:
    def __init__(self):
        self.inventory = InventoryManager.get_instance()

    def serve(self, beverage_type):
        beverage = BeverageFactory.create_beverage(beverage_type)
        self.inventory.consume(beverage.ingredients)
        print(f"{beverage.name} is ready!")
