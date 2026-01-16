from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.product import Product
from app.models.order import Order
from app.models.order_item import OrderItem

def create_order(db: Session, items):
    with db.begin():
        order = Order()
        db.add(order)
        db.flush()

        for item in items:
            product = (
                db.query(Product)
                .filter(Product.id == item.product_id)
                .with_for_update()
                .one_or_none()
            )

            if not product or product.stock_quantity < item.quantity:
                raise HTTPException(400, "Insufficient stock")

            product.stock_quantity -= item.quantity

            db.add(OrderItem(
                order_id=order.id,
                product_id=product.id,
                quantity=item.quantity,
                price_at_order=product.price
            ))

        return order