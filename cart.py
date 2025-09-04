"""
TASK: Create a ShoppingCart class.

Requirements:
1. Store cart items in a dictionary (item → quantity).
2. Provide a method to add items.
3. Provide a method to remove items.
4. Provide a method to clear the cart.
5. Provide a method to calculate total price (with price list).

Example Usage:
    prices = {"Shirt": 5000, "Shoes": 12000}
    cart = ShoppingCart(prices)
    cart.add_item("Shirt", 2)
    print(cart.calculate_total())  # 10000
    cart.remove_item("Shirt", 1)
    print(cart.calculate_total())  # 5000
"""

class ShoppingCart:
    def __init__(self, prices):
        self.prices = prices
        self.items = {}
        self.total = 0
        self.quantity = 0
        self.price = 0
        self.item = ""
        self.quantity = 0
        self.price = 0
        self.item = ""
        self.total = 0
    def add_item(self, item, quantity):
        self.item = item
        self.quantity = quantity
        self.items[self.item] = self.quantity
        self.total += self.quantity * self.prices[self.item]
        return self.total
    def remove_item(self, item, quantity):
        self.item = item
        self.quantity = quantity
        self.items[self.item] = self.quantity
        self.total -= self.quantity * self.prices[self.item]
        return self.total
    def clear(self):
        self.items = {}
        self.total = 0
        return self.total
    def calculate_total(self):
        return self.total
prices = {"Shirt": 5000, "Shoes": 12000}
cart = ShoppingCart(prices)
cart.add_item("Shirt", 2)
print(cart.calculate_total()) 
cart.remove_item("Shirt", 1)
print(cart.calculate_total())  
