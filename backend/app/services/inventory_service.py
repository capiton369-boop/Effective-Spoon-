from sqlalchemy.orm import Session
from app.models.inventory import Inventory
from app.schemas.inventory import InventoryCreate, InventoryUpdate

class InventoryService:
    
    @staticmethod
    def create_inventory(db: Session, inventory: InventoryCreate):
        db_inventory = Inventory(**inventory.dict())
        db.add(db_inventory)
        db.commit()
        db.refresh(db_inventory)
        return db_inventory
    
    @staticmethod
    def get_inventory_by_id(db: Session, inventory_id: int):
        return db.query(Inventory).filter(Inventory.id == inventory_id).first()
    
    @staticmethod
    def get_inventory_by_sku(db: Session, sku: str):
        return db.query(Inventory).filter(Inventory.sku == sku).first()
    
    @staticmethod
    def get_all_inventory(db: Session, skip: int = 0, limit: int = 100):
        return db.query(Inventory).offset(skip).limit(limit).all()
    
    @staticmethod
    def update_inventory(db: Session, inventory_id: int, inventory_update: InventoryUpdate):
        db_inventory = InventoryService.get_inventory_by_id(db, inventory_id)
        if not db_inventory:
            return None
        
        update_data = inventory_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_inventory, key, value)
        
        db.add(db_inventory)
        db.commit()
        db.refresh(db_inventory)
        return db_inventory
    
    @staticmethod
    def delete_inventory(db: Session, inventory_id: int):
        db_inventory = InventoryService.get_inventory_by_id(db, inventory_id)
        if db_inventory:
            db.delete(db_inventory)
            db.commit()
        return db_inventory
