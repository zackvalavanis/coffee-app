import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.order import OrderStatus
from app.schemas.order_item import OrderItemCreate, OrderItemResponse


class OrderResponse(BaseModel):
    id: int
    user_id: uuid.UUID
    status: OrderStatus
    order_time: datetime
    effective_time: datetime
    items: list[OrderItemResponse]

    model_config = ConfigDict(from_attributes=True)


class OrderCreate(BaseModel):
    user_id: uuid.UUID  # TODO: get from auth once login exists
    items: list[OrderItemCreate] = Field(min_length=1)
