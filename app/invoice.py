
from decimal import Decimal
from app.vendor import Vendor
from app.invoice_item import InvoiceItem


class Invoice:

    def __init__(self, invoice_number, vendor, invoice_items):
        self.invoice_number = invoice_number
        self.vendor = vendor
        self.invoice_items = invoice_items

    def calculate_subtotal(self):
        return sum(
            (item.calculate_total() for item in self.invoice_items),
            Decimal("0")
        )

    def display_invoice(self):

        print("Invoice Number:", self.invoice_number)

        print("Vendor:", self.vendor.vendor_name)

        print("Invoice Items:")

        for item in self.invoice_items:
            print(
                item.material_name,
                item.quantity,
                item.unit_price,
                item.calculate_total()
            )

        print("Subtotal:", self.calculate_subtotal())


# Create vendor

vendor = Vendor(
    "V001",
    "ABC Technologies",
    "abc@example.com"
)

# Create invoice items

items = [
    InvoiceItem("Laptop", 10, 40000),
    InvoiceItem("Monitor", 5, 15000)
]

# Create invoice

invoice = Invoice(
    "INV-1001",
    vendor,
    items
)

invoice.display_invoice()
