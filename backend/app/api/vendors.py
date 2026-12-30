
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.models import Vendor
from app.schemas.vendor import VendorCreate, VendorResponse


router = APIRouter(
    prefix="/vendors",
    tags=["Vendors"]
)


@router.post(
    "/",
    response_model=VendorResponse,
    status_code=status.HTTP_201_CREATED
)
def create_vendor(
    vendor_data: VendorCreate,
    db: Session = Depends(get_db)
):
    # Check whether vendor already exists
    existing_vendor = db.scalar(
        select(Vendor).where(
            Vendor.vendor_id == vendor_data.vendor_id
        )
    )

    if existing_vendor:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Vendor already exists"
        )

    # Create vendor record
    new_vendor = Vendor(**vendor_data.model_dump())

    db.add(new_vendor)
    db.commit()
    db.refresh(new_vendor)

    return new_vendor
