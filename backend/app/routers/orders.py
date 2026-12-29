from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models.menu_item import MenuItem
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.user import User
from app.schemas.order import OrderCreate, OrderResponse

router = APIRouter()


@router.get("/orders", response_model=list[OrderResponse])
def get_orders(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    orders = db.query(Order).filter(Order.user_id == user.id).all()
    return orders


@router.post("/orders", response_model=OrderResponse, status_code=201)
def create_order(
    new_order: OrderCreate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    now = datetime.now(timezone.utc)

    order = Order(
        user_id=user.id,
        order_time=now,
        effective_time=now,
    )

    for item in new_order.items:
        menu_item = db.query(MenuItem).filter(MenuItem.id == item.item_id).first()
        if menu_item is None:
            raise HTTPException(
                status_code=404, detail=f"Menu item {item.item_id} not found"
            )
        order.items.append(
            OrderItem(
                item_id=menu_item.id,
                quantity=item.quantity,
                unit_price=menu_item.price,
            )
        )

    db.add(order)
    db.commit()
    db.refresh(order)
    return order
