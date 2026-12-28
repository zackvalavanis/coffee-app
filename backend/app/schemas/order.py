import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.models.order import OrderStatus
from app.schemas.order_item import OrderItemResponse


class OrderResponse(BaseModel):
    id: int
    user_id: uuid.UUID
    status: OrderStatus
    order_time: datetime
    effective_time: datetime
    items: list[OrderItemResponse]

    model_config = ConfigDict(from_attributes=True)
