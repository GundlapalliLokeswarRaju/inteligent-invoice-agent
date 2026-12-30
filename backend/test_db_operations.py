
from uuid import uuid4
from decimal import Decimal

from sqlalchemy import select

from app.database.connection import SessionLocal
from app.database.models import Vendor, Invoice, InvoiceItem


db = SessionLocal()

try:
    # Generate unique test identifiers
    unique_id = uuid4().hex[:8]

    # Create vendor
    vendor = Vendor(
        vendor_id=f"TEST-{unique_id}",
        vendor_name="ABC Technologies",
        email="abc@example.com"
    )

    # Create invoice with invoice items
    invoice = Invoice(
        invoice_number=f"INV-TEST-{unique_id}",
        vendor=vendor,
        invoice_items=[
            InvoiceItem(
                material_name="Laptop",
                quantity=2,
                unit_price=Decimal("40000.00")
            ),
            InvoiceItem(
                material_name="Monitor",
                quantity=1,
                unit_price=Decimal("15000.00")
            )
        ]
    )

    # Insert records into the database
    db.add(invoice)
    db.flush()

    print("Vendor and invoice inserted successfully!")

    # Retrieve invoice from database
    saved_invoice = db.scalar(
        select(Invoice).where(
            Invoice.invoice_number == invoice.invoice_number
        )
    )

    print("\nRetrieved Invoice:")
    print("Invoice Number:", saved_invoice.invoice_number)
    print("Vendor:", saved_invoice.vendor.vendor_name)

    print("\nInvoice Items:")

    for item in saved_invoice.invoice_items:
        print(
            item.material_name,
            "| Quantity:", item.quantity,
            "| Unit Price:", item.unit_price
        )

    print("\nDatabase read test successful!")

    # Roll back test data
    db.rollback()
    print("\nTest transaction rolled back successfully!")

except Exception as error:
    db.rollback()
    print("Database operation failed!")
    print("Error:", error)

finally:
    db.close()
