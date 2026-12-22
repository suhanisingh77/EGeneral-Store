
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import DECIMAL
from datetime import date
from pydantic import BaseModel, ConfigDict
from typing import Optional

from database import SessionLocal
from modals import Product

app = FastAPI(title="EGeneral Store API")

# Database connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Product response schema
class ProductResponse(BaseModel):
    product_id: int
    product_name: Optional[str] = None
    brand: Optional[str] = None
    category_id: Optional[int] = None
    supplier_id: Optional[int] = None
    price: Optional[float] = None
    expiry_date: Optional[date] = None
    stock_quantity: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)


# Get all products
@app.get("/products", response_model=list[ProductResponse])
def get_products(db: Session = Depends(get_db)):
    return db.query(Product).all()
