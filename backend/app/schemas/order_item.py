from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class OrderItemResponse(BaseModel):
    id: int
    order_id: int
    item_id: int
    quantity: int
    unit_price: Decimal

    model_config = ConfigDict(from_attributes=True)


class OrderItemCreate(BaseModel):
    item_id: int
    quantity: int = Field(gt=0)
