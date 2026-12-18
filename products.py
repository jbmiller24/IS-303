
class Product:
    def __init__(self, name, price, description, review_count, category):
        self.name = name
        self.price = float(price)
        self.description = description
        self.review_count = int(review_count)
        self.category = category

    def is_budget(self):
        return self.price < 100

    def is_popular(self):
        return self.review_count > 10

    def to_dict(self):
        return {
            "Name": self.name,
            "Price": self.price,
            "Description": self.description,
            "Review Count": self.review_count,
            "Category": self.category,
            "Budget": self.is_budget(),
            "Popular": self.is_popular()
        }


class Laptop(Product):
    def __init__(self, name, price, description, review_count):
        super().__init__(name, price, description, review_count, "Laptop")

    def is_budget(self):
        return self.price < 500


class Tablet(Product):
    def __init__(self, name, price, description, review_count):
        super().__init__(name, price, description, review_count, "Tablet")

    def is_budget(self):
        return self.price < 150


class Phone(Product):
    def __init__(self, name, price, description, review_count):
        super().__init__(name, price, description, review_count, "Phone")

    def is_budget(self):
        return self.price < 100