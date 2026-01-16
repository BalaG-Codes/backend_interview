from fastapi import FastAPI
from app.api import products, orders
from app.models.base import Base
from app.core.database import engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Logistics Microservice")

app.include_router(products.router, prefix="/products")
app.include_router(orders.router, prefix="/orders")