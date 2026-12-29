
from decimal import Decimal


class InvoiceItem:

    def __init__(self, material_name, quantity, unit_price):
        self.material_name = material_name
        self.quantity = quantity
        self.unit_price = Decimal(str(unit_price))

    def calculate_total(self):
        return self.quantity * self.unit_price


# Create invoice items

item1 = InvoiceItem("Laptop", 10, 40000)
item2 = InvoiceItem("Monitor", 5, 15000)

print("Laptop Total:", item1.calculate_total())
print("Monitor Total:", item2.calculate_total())
