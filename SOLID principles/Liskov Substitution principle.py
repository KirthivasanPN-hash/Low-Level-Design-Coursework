"""
states that objects of superclass can be replaced with objects of subclass without altering the correctness of the program
Thus expecting the subclass in place to parent class to perform independent operations


No client should be forced to depend on methods it doesn't use. Split large interfaces in smaller, more specific ones.
"""

class DebitCard(PaymentMethod):
    def __init__(self, limit):
        self.limit = limit

    def pay(self, amount:float) -> bool:
        if amount <= self.limit:
            self.limit-=amount
            print(f"Paid {amount} using DebitCard")
            return True
        print("Credit limit exceeded")
        return False


class CreditCard(PaymentMethod):
    def __init__(self, limit: float):
        self.limit = limit

    def pay(self, amount: float) -> bool:
        if amount <= self.limit:
            self.limit -= amount
            print(f"Paid {amount} using CreditCard")
            return True
        print("Credit limit exceeded")
        return False

# this is violation code because it will throw an exception
class FaultyWallet(PaymentMethod):
    def pay(self, amount: float) -> bool:
        raise RuntimeError("Wallet payments not implemented yet")  # ❌


# another doubt can subclass extend another subclass? : yes
class SecureDebitCard(DebitCard):   # ✅ extends another subclass
    def __init__(self, balance: float, pin: str):
        super().__init__(balance)
        self.pin = pin

    def pay(self, amount: float, pin: str = None) -> bool:
        if pin != self.pin:
            print("Invalid PIN")
            return False
        return super().pay(amount)   # call parent class method

