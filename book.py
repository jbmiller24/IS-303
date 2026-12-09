from product import Product

class Book(Product):
    def __init__(self, name, price, author):
        # Initialize the inherited Product Attributes
        super().__init__(name, price)

        self.author = author

    def display_info(self):
        return f"{super().display_info()} | Author: {self.author}"