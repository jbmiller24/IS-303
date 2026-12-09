from product import Product

class VideoGame(Product):
    def __init__(self, name, price, console):
        super().__init__(name, price)
        
        self.console = console
        
    def display_info(self):
        return f"{super().display_info()} | Console: {self.console}"