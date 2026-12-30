
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.vendor import VendorResponse


# Schema for individual invoice items
class InvoiceItemCreate(BaseModel):
    material_name: str = Field(min_length=1, max_length=200)
    quantity: int = Field(gt=0)
    unit_price: Decimal = Field(ge=0, max_digits=12, decimal_places=2)


# Schema for creating an invoice
class InvoiceCreate(BaseModel):
    invoice_number: str = Field(min_length=1, max_length=100)
    vendor_id: str
    invoice_items: list[InvoiceItemCreate] = Field(min_length=1)


# Schema for returning invoice item details
class InvoiceItemResponse(BaseModel):
    id: int
    material_name: str
    quantity: int
    unit_price: Decimal

    model_config = ConfigDict(from_attributes=True)


# Schema for returning complete invoice details
class InvoiceResponse(BaseModel):
    id: int
    invoice_number: str
    created_at: datetime
    vendor: VendorResponse
    invoice_items: list[InvoiceItemResponse]

    model_config = ConfigDict(from_attributes=True)
