# Looking into the example for Decorator pattern
from abc import ABC, abstractmethod


# Beverage Decorator
class Beverage(ABC):
    @abstractmethod
    def get_price(self):
        pass

    @abstractmethod
    def get_content(self):
        pass

class Coffee(Beverage):

    def get_price(self):
        return 2

    def get_content(self):
        return "Coffee"


class Tea(Beverage):

    def get_price(self):
        return 1

    def get_content(self):
        return "Tea"


class BeverageDecorator(Beverage):
    def __init__(self, beverage):
        self.beverage = beverage


class ExtraMilk(BeverageDecorator):

    def get_price(self):
        return self.beverage.get_price()+1

    def get_content(self):
        return self.beverage.get_content()+"Extra Milk"

class ExtraSweet(BeverageDecorator):
    def get_price(self):
        return self.beverage.get_price()+0.5

    def get_content(self):
        return self.beverage.get_content()+"Sweet"

# execution
drink1 = Coffee()
print(f"drink1: {drink1.get_content()}")
print(f"drink1 price: {drink1.get_price()}")


drink1 = ExtraMilk(drink1)
print(f"drink1: {drink1.get_content()}")
print(f"drink1 price: {drink1.get_price()}")

drink2 = ExtraSweet(Tea())
print(f"drink 2: {drink2.get_content()}")
print(f"drink2 price: {drink2.get_price()}")
