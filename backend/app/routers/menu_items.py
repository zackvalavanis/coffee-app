import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.menu_item import MenuItem
from app.schemas.menu_item import MenuItemCreate, MenuItemResponse
from app.schemas.user import UserResponse
from app.models.user import User

router = APIRouter()


@router.get("/menu_items", response_model=list[MenuItemResponse])
def get_menu_items(db: Session = Depends(get_db)):
    items = db.query(MenuItem).all()
    return items


@router.get("/menu_items/{menu_item_id}", response_model=MenuItemResponse)
def get_menu_item(menu_item_id: int, db: Session = Depends(get_db)):
    menu_item = db.query(MenuItem).filter(MenuItem.id == menu_item_id).first()
    if not menu_item:
        raise HTTPException(status_code=404, detial="No menu item found")
    return menu_item


@router.post("/menu_items", response_model=MenuItemResponse)
def create_menu_item(
    user_id: uuid.UUID,
    item: MenuItemCreate,
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.id == user_id).first()

    if not user or not user.is_admin:
        raise HTTPException(
            status_code=403, detail="Must be admin to create menu items."
        )
    new_item = MenuItem(
        item_name=item.item_name,
        image_url=item.image_url,
        stock_quantity=item.stock_quantity,
        is_available=item.is_available,
        price=item.price,
    )

    db.add(new_item)
    db.commit()
    db.refresh(new_item)

    return new_item
