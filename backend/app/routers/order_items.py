from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.order_item import OrderItem
from app.schemas.order_item import OrderItemCreate, OrderItemResponse

router = APIRouter()


@router.get("/order_items", response_model=list[OrderItemResponse])
def get_order_items(db: Session = Depends(get_db)):
    return db.query(OrderItem).all()


# A) One line item by its own id
@router.get("/order_items/{order_item_id}", response_model=OrderItemResponse)
def get_order_item(order_item_id: int, db: Session = Depends(get_db)):
    order_item = db.query(OrderItem).filter(OrderItem.id == order_item_id).first()
    if order_item is None:
        raise HTTPException(status_code=404, detail="Order item not found")
    return order_item


# B) All line items in one order (the receipt)
@router.get("/orders/{order_id}/items", response_model=list[OrderItemResponse])
def get_items_for_order(order_id: int, db: Session = Depends(get_db)):
    return db.query(OrderItem).filter(OrderItem.order_id == order_id).all()
