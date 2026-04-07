from fastapi import FastAPI # FastAPI → main web framework
import models # your database tables (SQLAlchemy ORM)
from db import engine # database connection
from routers import items # router module for endpoints

# Creates all tables in the database, Reads from models.Base
models.Base.metadata.create_all(bind=engine)

# Creates FastAPI app instance
app = FastAPI()

# Registers routes from items.py ,All endpoints will be under /items ,Example: /items/, /items/1
app.include_router(items.router, prefix="/items", tags=["Items"])

# Root endpoint, Just a test route
@app.get("/")
def root():
    return {"message": "FastAPI with Database is running"}