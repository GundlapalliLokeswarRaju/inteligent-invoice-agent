
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.models import Vendor, Invoice, InvoiceItem
from app.schemas.invoice import InvoiceCreate, InvoiceResponse


router = APIRouter(
    prefix="/invoices",
    tags=["Invoices"]
)


@router.post(
    "/",
    response_model=InvoiceResponse,
    status_code=status.HTTP_201_CREATED
)
def create_invoice(
    invoice_data: InvoiceCreate,
    db: Session = Depends(get_db)
):

    # Check whether invoice already exists
    existing_invoice = db.scalar(
        select(Invoice).where(
            Invoice.invoice_number == invoice_data.invoice_number
        )
    )

    if existing_invoice:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Invoice already exists"
        )

    # Find vendor using vendor business ID
    vendor = db.scalar(
        select(Vendor).where(
            Vendor.vendor_id == invoice_data.vendor_id
        )
    )

    if not vendor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vendor not found"
        )

    # Create invoice items
    invoice_items = [
        InvoiceItem(**item.model_dump())
        for item in invoice_data.invoice_items
    ]

    # Create invoice and associate vendor and items
    new_invoice = Invoice(
        invoice_number=invoice_data.invoice_number,
        vendor=vendor,
        invoice_items=invoice_items
    )

    try:
        db.add(new_invoice)
        db.commit()
        db.refresh(new_invoice)

    except Exception:
        db.rollback()
        raise

    return new_invoice

# GET API - Retrieve all invoices
@router.get(
    "/",
    response_model=list[InvoiceResponse]
)
def get_all_invoices(
    db: Session = Depends(get_db)
):
    invoices = db.scalars(
        select(Invoice).order_by(Invoice.id)
    ).all()

    return invoices


# GET API - Retrieve invoice by ID
@router.get(
    "/{invoice_id}",
    response_model=InvoiceResponse
)
def get_invoice_by_id(
    invoice_id: int,
    db: Session = Depends(get_db)
):
    invoice = db.scalar(
        select(Invoice).where(
            Invoice.id == invoice_id
        )
    )

    if not invoice:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Invoice not found"
        )

    return invoice
