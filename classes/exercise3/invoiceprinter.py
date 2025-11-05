from classes.exercise3.order import Order


class InvoicePrinter:
    @staticmethod
    def print_invoice(order: Order):
        print(f"the item of the order is:")
        for i in order.items:
            print(i)
        print(f"and the total price: {order.total_price}")