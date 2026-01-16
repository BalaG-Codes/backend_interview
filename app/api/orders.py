from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.schemas.order import OrderCreate
from app.services.order_service import create_order
from app.models.order import Order, OrderStatus

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create(data: OrderCreate, db: Session = Depends(get_db)):
    return create_order(db, data.items)

@router.patch("/{order_id}/status")
def update_status(order_id: int, status: OrderStatus, db: Session = Depends(get_db)):
    order = db.query(Order).get(order_id)
    if not order:
        raise HTTPException(404, "Order not found")

    if order.status == OrderStatus.cancelled:
        raise HTTPException(400, "Cannot modify cancelled order")

    order.status = status
    db.commit()
    return order