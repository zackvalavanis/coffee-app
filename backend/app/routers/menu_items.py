from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.menu_item import MenuItem
from app.schemas.menu_item import MenuItemCreate, MenuItemResponse

router = APIRouter()


@router.get("/menu_items", response_model=list[MenuItemResponse])
def get_menu_items(db: Session = Depends(get_db)): 
  items = db.query(MenuItem).all()
  return items

@router.get("/menu_itmes/{menu_item.id}", response_model=MenuItemResponse)
def get_menu_item(db: Session = Depends(get_db)): 
  