from sqlalchemy import Boolean, Column, Integer, Numeric, String, true
from sqlalchemy.orm import relationship

from app.database import Base


class MenuItem(Base):
    __tablename__ = "menu_items"
    id = Column(Integer, primary_key=True)
    item_name = Column(String, nullable=False, unique=True)
    stock_quantity = Column(Integer, nullable=True)
    price = Column(Numeric(10, 2), nullable=False)
    image_url = Column(String, nullable=True)
    is_available = Column(Boolean, nullable=False, default=True, server_default=true())
