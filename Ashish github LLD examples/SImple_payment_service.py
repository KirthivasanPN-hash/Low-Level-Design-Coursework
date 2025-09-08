from abc import ABC, abstractmethod


# interface for payment method
class PaymentMethod(ABC):
    @abstractmethod
    def pay(self):
        pass

class Card(PaymentMethod):
    def __init__(self, card_no:str, username:str):
        self.card_no = card_no
        self.username = username


    # getters
    def get_card_no(self):
        return self.card_no

    def get_username(self):
        return self.username

class CreditCard(Card):
    def pay(self):
        print(f"Payment method chosen is credit card {self.card_no}")

class DebitCard(Card):
    def pay(self):
        print(f"User {self.username} Payment method chosen is debit card {self.card_no}")

class UPI(PaymentMethod):
    def __init__(self, upi_id: str):
        self.upi_id = upi_id

    def pay(self):
        print(f"Payment method chosen is UPI {self.upi_id}")

class Wallet(PaymentMethod):
    def pay(self):
        print("Making payment via Wallet")


class PaymentService:
    # we can use dictionary to store all the payment service

    def __init__(self):
        self.payment_methods: dict[str, PaymentMethod] = {}

    def add_payment(self, name: str, pm: PaymentMethod):
        self.payment_methods[name] = pm

    def make_payment(self, name: str):
        pm = self.payment_methods.get(name)
        if pm:
            pm.pay()

        else:
            print("No payment method found")




# --------------------------
# Client Code (main)
# --------------------------
if __name__ == '__main__':
    ps = PaymentService()
    ps.add_payment("KirthiDebitcard", DebitCard("1234", "Kirthivasan PN") )
    ps.add_payment("SushantCreditCard", CreditCard("4567", "Sushant PN"))
    ps.add_payment("SubaUPI", UPI("789"))

    ps.make_payment("KirthiDebitcard")
    ps.make_payment("SushantCreditCard")
    ps.make_payment("SubaUPI")


