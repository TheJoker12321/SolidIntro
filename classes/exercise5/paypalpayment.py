from classes.exercise5.payment import Payment


class PayPalPayment(Payment):
    def pay(self, amount):
        print("this is paypal payment")
