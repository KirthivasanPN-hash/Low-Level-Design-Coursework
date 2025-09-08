"""

ensures classes are not burdened with methods they don't need
better design by breaking large interfaces into smaller ones
"""
# ----- Bad code open for modification ----

from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: float): ...

    @abstractmethod
    def refund(self, amount: float): ...

    @abstractmethod
    def generate_qr_code(self) -> str: ...

    @abstractmethod
    def apply_cashback(self, amount: float): ...


class DebitCard(PaymentMethod):
    def pay(self, amount: float):
        print(f"Paid {amount} via DebitCard")

    def refund(self, amount: float):
        print(f"Refunded {amount} to DebitCard")

    def generate_qr_code(self) -> str:  # ❌ irrelevant for card
        raise NotImplementedError("DebitCard cannot generate QR codes")

    def apply_cashback(self, amount: float):  # ❌ maybe irrelevant too
        raise NotImplementedError("DebitCard has no cashback")


# ----- Good code open for modification ---- #

class Payable(ABC):
    @abstractmethod
    def pay(self, amount: float): ...

class Refundable(ABC):
    @abstractmethod
    def refund(self, amount: float): ...

class QRPayable(ABC):
    @abstractmethod
    def generate_qr_code(self) -> str: ...

class CashbackApplicable(ABC):
    @abstractmethod
    def apply_cashback(self, amount: float): ...


each class with its own preferences


class DebitCard(Payable, Refundable):
    def pay(self, amount: float):
        print(f"Paid {amount} via DebitCard")

    def refund(self, amount: float):
        print(f"Refunded {amount} to DebitCard")


class UPI(Payable, QRPayable):
    def pay(self, amount: float):
        print(f"Paid {amount} via UPI")

    def generate_qr_code(self) -> str:
        return "upi://qrcode123"


class Wallet(Payable, CashbackApplicable):
    def __init__(self, balance: float):
        self.balance = balance

    def pay(self, amount: float):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Paid {amount} via Wallet")
        else:
            print("Insufficient funds in Wallet")

    def apply_cashback(self, amount: float):
        self.balance += amount
        print(f"Cashback of {amount} applied to Wallet")



