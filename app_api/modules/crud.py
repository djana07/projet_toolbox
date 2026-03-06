from sqlalchemy.orm import Session
from models.models import DataItemModel
from pydantic import BaseModel

class DataItem(BaseModel):
    name: str
    value: float

def create_item(db: Session, item: DataItem):
    db_item = DataItemModel(name=item.name, value=item.value)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def get_items(db: Session):
    return db.query(DataItemModel).all()