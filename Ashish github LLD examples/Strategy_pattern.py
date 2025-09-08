
"""
This is useful when there is large if-else and switch statement
# strategy pattern
# approach will have a class Payment method
# Will easier approach
"""


class PaymentStrategy:
    def pay(self, amount):
        pass

class CreditCardPayment(PaymentStrategy):
    def __init__(self, card_number):
        self.card = card_number

    def pay(self, amount):
        print(f'Paid ${amount} using Credit card number {self.card[-4:]}')


class PayPalPayment(PaymentStrategy):
    def _init__(self, email):
        self.email = email

    def pay(self, amount):
        print(f'Paid ${amount} using PayPal email {self.email}')


class Order:
    def __init__(self, amount):
        self.amount = amount
        self.payment_strategy = None


    def set_payment_strategy(self, strategy: PaymentStrategy):
        self.payment_strategy = strategy

    def checkout(self):
        if not self.payment_strategy:
            raise Exception("Payment method not set")
        self.payment_strategy.pay(self.amount)




