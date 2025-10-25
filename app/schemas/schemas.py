from pydantic import BaseModel, Field
from typing import Optional

class CustomerCreate(BaseModel):
    name: str
    email: str

class MerchantCreate(BaseModel):
    name: str
    address: str

class DasherCreate(BaseModel):
    name: str
    vehicle: Optional[str] = None

class OrderCreate(BaseModel):
    customer_id: int
    merchant_id: int
    items: str = Field(..., description="JSON string of items/qty/prices")
