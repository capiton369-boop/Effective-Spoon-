from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.config import get_db
from app.models.inventory import Inventory
from app.schemas.inventory import InventoryCreate, InventoryUpdate, InventoryResponse
from app.services.inventory_service import InventoryService

router = APIRouter(prefix="/api/inventory", tags=["inventory"])

@router.post("/", response_model=InventoryResponse)
def create_inventory(inventory: InventoryCreate, db: Session = Depends(get_db)):
    """Create a new inventory item"""
    existing = InventoryService.get_inventory_by_sku(db, inventory.sku)
    if existing:
        raise HTTPException(status_code=400, detail="SKU already exists")
    return InventoryService.create_inventory(db, inventory)

@router.get("/{inventory_id}", response_model=InventoryResponse)
def get_inventory(inventory_id: int, db: Session = Depends(get_db)):
    """Get inventory item by ID"""
    db_inventory = InventoryService.get_inventory_by_id(db, inventory_id)
    if not db_inventory:
        raise HTTPException(status_code=404, detail="Inventory item not found")
    return db_inventory

@router.get("/", response_model=list[InventoryResponse])
def list_inventory(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """List all inventory items"""
    return InventoryService.get_all_inventory(db, skip=skip, limit=limit)

@router.put("/{inventory_id}", response_model=InventoryResponse)
def update_inventory(inventory_id: int, inventory_update: InventoryUpdate, db: Session = Depends(get_db)):
    """Update an inventory item"""
    updated = InventoryService.update_inventory(db, inventory_id, inventory_update)
    if not updated:
        raise HTTPException(status_code=404, detail="Inventory item not found")
    return updated

@router.delete("/{inventory_id}")
def delete_inventory(inventory_id: int, db: Session = Depends(get_db)):
    """Delete an inventory item"""
    deleted = InventoryService.delete_inventory(db, inventory_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Inventory item not found")
    return {"message": "Inventory item deleted successfully"}
