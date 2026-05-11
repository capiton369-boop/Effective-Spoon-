from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class InventoryBase(BaseModel):
    sku: str
    product_name: str
    description: Optional[str] = None
    quantity: int
    unit_price: float
    supplier_id: Optional[int] = None
    location: Optional[str] = None
    is_active: bool = True

class InventoryCreate(InventoryBase):
    pass

class InventoryUpdate(BaseModel):
    product_name: Optional[str] = None
    description: Optional[str] = None
    quantity: Optional[int] = None
    unit_price: Optional[float] = None
    supplier_id: Optional[int] = None
    location: Optional[str] = None
    is_active: Optional[bool] = None

class InventoryResponse(InventoryBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True
