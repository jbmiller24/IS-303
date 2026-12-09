
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display_info(self):
        return f"{self.name} - ${self.price:.2f}"

    def apply_discount(self, percent):
        self.price = self.price * (1 - percent / 100)