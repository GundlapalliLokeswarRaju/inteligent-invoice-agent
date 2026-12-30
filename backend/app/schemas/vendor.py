
from pydantic import BaseModel, ConfigDict, EmailStr


# Schema for creating a vendor
class VendorCreate(BaseModel):
    vendor_id: str
    vendor_name: str
    email: EmailStr


# Schema for returning vendor information
class VendorResponse(BaseModel):
    id: int
    vendor_id: str
    vendor_name: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)
