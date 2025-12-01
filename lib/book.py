class Book:
    def __init__(self, title, author, pages, price):
        self.title = title
        self.author = author
        self.pages = pages
        self._price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative")
        self._price = value

    def apply_discount(self, percent):
        """Reduce the price by a given percentage (0-100)."""
        if not 0 <= percent <= 100:
            raise ValueError("Discount must be between 0 and 100")
        discount_amount = self.price * (percent / 100)
        self.price -= discount_amount

    def __str__(self):
        return f"{self.title} by {self.author}, {self.pages} pages, ${self.price}"

