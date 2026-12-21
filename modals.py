from sqlalchemy import Column, Integer, String, DECIMAL, Date
from database import Base

class Product(Base):
    __tablename__ = "products"

    product_id = Column(Integer, primary_key=True)
    product_name = Column(String(100))
    brand = Column(String(50))
    category_id = Column(Integer)
    supplier_id = Column(Integer)
    price = Column(DECIMAL(10,2))
    expiry_date = Column(Date)
    stock_quantity = Column(Integer)