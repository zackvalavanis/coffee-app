from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class MenuItemResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    item_name: str
    stock_quantity: int | None
    price: Decimal
    image_url: str | None
    is_available: bool


class MenuItemCreate(BaseModel):
    item_name: str
    image_url: str | None = None
    stock_quantity: int | None = None
    is_available: bool = False
    price: Decimal = Field(ge=0.50)
