from sqlalchemy import Column, Integer, ForeignKey, Numeric
from app.models.base import Base

class OrderItem(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True)
    order_id = Column(ForeignKey("orders.id"))
    product_id = Column(ForeignKey("products.id"))
    quantity = Column(Integer, nullable=False)
    price_at_order = Column(Numeric(10,2), nullable=False)