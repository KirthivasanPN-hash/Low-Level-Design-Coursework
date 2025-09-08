"""
Real-world usage
In web apps:
A UserService only manages user data.
An EmailService only sends emails.
If you mixed them (UserService also sending emails), you’d violate SRP.
In Django/FastAPI:
Models represent data.
Views handle HTTP requests.
Serializers/Validators handle input validation.
✅ Each layer has its own responsibility.


PaymentMethod (interface / abstract class)

Responsibility: define a contract for payment (pay()).

It doesn’t handle storage, logging, or users → only describes how a payment should behave.

DebitCard, CreditCard, UPI, Wallet

Responsibility: implement pay() for that specific payment type.

Each class only changes if that payment logic changes.

✅ Follows SRP.

PaymentService

Responsibility: store available payment methods and call pay().

It doesn’t care how payment happens internally.

✅ Follows SRP.
"""


