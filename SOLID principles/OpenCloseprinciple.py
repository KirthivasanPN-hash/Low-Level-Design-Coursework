"""
Software entities (classes, mopdules, functions) open for extension but closed for modification

Adding new functionalities using inheritance or composition without modifying the exisiting code

Eg: take an interface (payment method) and that can be used

For good code: PaymentProcessor depends on an abstraction (PaymentMethod) and calls pay() without caring which concrete class it is.
A concrete class is a fully implemented, instantiable class that provides complete, functional code for all its methods and properties
"""


# ----- Bad code open for modification ----
class PaymentProcessor:
    def pay(self, payment: dict):
        ptype = payment.get("type")
        if ptype == "debit":
            print(f"Paying with DebitCard {payment['card_no']}")
    
        elif ptype == "credit":
            print(f"Paying with CreditCard {payment['card_no']}")
    
        elif ptype == "upi":
            print(f"Paying with UPI {payment['upi_id']}")
        else:
            raise ValueError(f"Unknown payment type: {ptype}")

# # Usage
# processor = PaymentProcessor()
# processor.pay({"type": "debit", "card_no": "1234"})
# processor.pay({"type": "credit", "card_no": "5678"})
# processor.pay({"type": "upi", "upi_id": "kirthi@upi"})


# Adding ApplePay later?
# -> You must MODIFY PaymentProcessor and add another elif. That's an OCP violation.



#### Good Code ######

from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def pay(self) -> None:
        pass

class DebitCard(PaymentMethod):
    def __init__(self, card_no: str):
        self.card_no = card_no

    def pay(self):
        print(f"Paying with DebitCard {self.card_no}")

class CreditCard(PaymentMethod):
    def __init__(self, card_no: str):
        self.card_no = card_no

    def pay(self):
        print(f"Paying with CreditCard {self.card_no}")

class UPI(PaymentMethod):
    def __init__(self, upi_id: str):
        self.upi_id = upi_id

    def pay(self):
        print(f"Paying with UPI {self.upi_id}")

class PaymentProcessor:
    def pay(self, method: PaymentMethod):
        # No if/elif here — just polymorphism
        method.pay()

# Usage
processor = PaymentProcessor()
processor.pay(DebitCard("1234"))
processor.pay(CreditCard("5678"))
processor.pay(UPI("kirthi@upi"))

# Adding ApplePay later? Just add a new class:
class ApplePay(PaymentMethod):
    def __init__(self, token: str):
        self.token = token

    def pay(self):
        print(f"Paying with ApplePay token={self.token}")
