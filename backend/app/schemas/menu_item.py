from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class MenuItemResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    item_name: str
    stock_quantity: int | None
    price: Decimal
    image_url: str | None
    is_available: bool
