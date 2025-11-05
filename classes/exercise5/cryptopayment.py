from classes.exercise5.payment import Payment


class CryptoPayment(Payment):
    def pay(self, amount):
        print("this is crypto payment")