import uuid

from sqlalchemy import Boolean, Column, DateTime, String, false, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    is_admin = Column(Boolean, nullable=False, default=False, server_default=false())
    is_member = Column(Boolean, nullable=False, default=False, server_default=false())
    hashed_password = Column(String, nullable=False)

    orders = relationship("Order", back_populates="user")
