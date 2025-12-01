class Shoe:
    def __init__(self, brand, size, color, price):
        self.brand = brand
        self._size = size
        self.color = color
        self._price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative")
        self._price = value

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        if value <= 0:
            raise ValueError("Size must be positive")
        self._size = value

    def apply_discount(self, percent):
        """Reduce the price by a given percentage (0-100)."""
        if not 0 <= percent <= 100:
            raise ValueError("Discount must be between 0 and 100")
        discount_amount = self.price * (percent / 100)
        self.price -= discount_amount

    def __str__(self):
        return f"{self.brand} shoe, size {self.size}, color {self.color}, ${self.price}"

