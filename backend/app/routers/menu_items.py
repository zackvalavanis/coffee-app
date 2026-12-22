from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import require_admin
from app.models.menu_item import MenuItem
from app.models.user import User
from app.schemas.menu_item import MenuItemCreate, MenuItemResponse

router = APIRouter()


@router.get("/menu_items", response_model=list[MenuItemResponse])
def get_menu_items(db: Session = Depends(get_db)):
    items = db.query(MenuItem).all()
    return items


@router.get("/menu_items/{menu_item_id}", response_model=MenuItemResponse)
def get_menu_item(menu_item_id: int, db: Session = Depends(get_db)):
    menu_item = db.query(MenuItem).filter(MenuItem.id == menu_item_id).first()

    if not menu_item:
        raise HTTPException(status_code=404, detail="No menu item found")
    return menu_item


@router.post("/menu_items", response_model=MenuItemResponse, status_code=201)
def create_menu_item(
    item: MenuItemCreate,
    user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):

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


@router.put("/menu_items/{menu_item_id}", response_model=MenuItemResponse)
def update_items(
    menu_item_id: int,
    item: MenuItemCreate,
    user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):

    update_item = db.query(MenuItem).filter(MenuItem.id == menu_item_id).first()

    if not update_item:
        raise HTTPException(status_code=404, detail="No menu item found")

    update_item.item_name = item.item_name
    update_item.image_url = item.image_url
    update_item.stock_quantity = item.stock_quantity
    update_item.is_available = item.is_available
    update_item.price = item.price

    db.commit()
    db.refresh(update_item)

    return update_item


@router.delete("/menu_items/{menu_item_id}")
def delete_item(
    menu_item_id: int,
    user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):

    item_to_be_deleted = db.query(MenuItem).filter(MenuItem.id == menu_item_id).first()

    if not item_to_be_deleted:
        raise HTTPException(status_code=404, detail="No menu item found")

    db.delete(item_to_be_deleted)
    db.commit()

    return {"message": f"Deleted {item_to_be_deleted.item_name}"}
