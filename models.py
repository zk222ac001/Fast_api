# Import SQLAlchemy column types
from sqlalchemy import Column, Integer, String, Float
# Base → parent class for all tables
from db import Base

# Defines a table model
class ItemDB(Base):
    __tablename__ = "items"
    # Primary key index=True → faster search
    id = Column(Integer, primary_key=True, index=True)
    # Table columns
    name = Column(String)
    price = Column(Float)