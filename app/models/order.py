import enum
from sqlalchemy import Column, Integer, DateTime, Enum
from sqlalchemy.sql import func
from app.models.base import Base

class OrderStatus(enum.Enum):
    pending = "Pending"
    shipped = "Shipped"
    cancelled = "Cancelled"

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True)
    created_at = Column(DateTime, server_default=func.now())
    status = Column(Enum(OrderStatus), default=OrderStatus.pending)