from classes.exercise5.payment import Payment


class CreditCardPayment(Payment):
    def pay(self, amount):
        print("this is creditcard")