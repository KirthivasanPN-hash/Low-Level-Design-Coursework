# mostly follows a singleton pattern
# requirements gathering
"""
Coffee ingredients
Dynamic state change
Ingredients basewd on type of coffee

Steps to implement
"""
from enum import Enum

class Coffee(Enum):
    espresso = ("ESPRESSO", 1)
    capuccino = ("CAPUCCINO", 2)
    latte = ("LATTE", 3)

    def __init__(self, label, price):
        self.label = label
        self.price = price

class Ingredients:

    def __int__(self, water=0,milk=0, coffeepowder=0):
        self.milk = milk
        self.water = water
        self.coffeepowder = coffeepowder


    def __str__(self):
        return f"Water: {self.water}, Milk: {self.milk}, Coffeepowder: {self.coffee}"

class CoffeeRecipe:

    def __init__(self):
        self.recipes = {
            Coffee.espresso: Ingredients(water=1,milk=0,coffeepowder=1),
            Coffee.capuccino: Ingredients(water=1, milk=1,coffeepowder=1)
            Coffee.latte: Ingredients(water=1,milk=2,coffeepowder=1)
        }

    def get_recipe(self, coffee_type):
        return self.recipes[coffee_type] # dictionary lookup


class Inventory:
    def __init__self(self):
        self.ingredients = Ingredients(water=0,milk=10,coffeepowder=10)
        self.cups = 10


    def add(self,water,milk, coffeepowder):
        self.ingredients.water += water
        self.ingredients.milk += milk
        self.ingredients.coffeepowder += coffeepowder

    def update(self, recipe: Ingredients):

        self.ingredients.coffeepowder -= recipe.coffeepowder
        self.ingredients.milk -= recipe.milk
        self.ingredients.water -= recipe.water

    def has_ingredients(self, recipe: Ingredients):
        return (self.ingredients.water>=recipe.water) and (self.ingredients.milk>=recipe.milk) and (self.ingredients.coffeepowder>=recipe.coffeepowder)

    def get_qty(self):
        return self.ingredients


# state Interface
from abc import ABC
class CoffeeState(ABC):
    def __init__(self, vendingmachine):
        self.vendingmachine = vendingmachine

    def select_coffee(self):
        pass

    def insert_coins(self):
        pass

    def dispense_coffee(self):
        pass

    def return_change(self):
        pass

# Idle state

class IdleState(CoffeeState):
    def __init__(self):
        self.vendingmachine = vendingmachine

    def select_coffee(self, coffee_type: Coffee):
        print(coffee_type)
        CR = CoffeeRecipe()
        recipe = CR.get_recipe(coffee_type)
        if self.vendingmachine.has_ingredients(recipe):
            self.vendingmachine.selected_product = coffee_type
            self.vendingmachine.set_state(self.vendingmachine.readystate)

            print("selected product : ", coffee_type.label)

        else:
            print("selected product not available")

class ReadyState(CoffeeState):
    def __init__(self):
        self.vendingmachine = vendingmachine


    def insert_coins(self, cost):
        if self.vendingmachine.totalcost >= self.vendingmachine.selected_prduct.price:
            print("Brewing Coffee ... ")

            self.vendingmachine.set_state(self.vendingmachine.dispensestate)
            self.vendingmachine.dispense_coffee()

        else:
            print("Insufficient funds ..")


class DispenseState(CoffeeState):
    def __init__(self, vendingmachine):
        self.vendingmachine = vendingmachine

    def dispense_coffee(self):
        coffee_type = self.vendingmachine.selected_product
        CR = CoffeeRecipe()
        recipe = CR.get_recipe(coffee_type)
        self.vendingmachine.inventory.update(recipe)
        print("Coffee is here")
        self.vendingmachine.set_state(self.vendingmachine.returnstate)
        self.vendingmachine.return_change()


# Return State
class ReturnState(CoffeeState):
    def __init__(self, vendingmachine):
        self.vendingmachine = vendingmachine

    def return_change(self):
        if self.vendingmachine.totalcost > self.vendingmachine.selected_product.price:
            change = self.vendingmachine.totalcost - self.vendingmachine.selected_product.price
            self.vendingmachine.totalcost -= change
            print("please collect your change : ", change)
        else:
            print(" No returns ")

        self.vendingmachine.revenue += self.vendingmachine.totalcost
        self.vendingmachine.totalcost = 0
        self.vendingmachine.selected_product = None
        self.vendingmachine.set_state(self.vendingmachine.idlestate)
        print("Remaining:", self.vendingmachine.inventory.get_qty())



from threading import Lock
class VendingMachine:
    _instance = None
    _lock = Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance = super().__new__(cls):
                cls._instance.inventory = Inventory()
                cls._instance.idlestate = IdleState(cls._instance)
                cls._instance.returnstate = ReadyState(cls._instance)

                cls._instance.currentstate = cls._instance.idlestate

                cls._instance






