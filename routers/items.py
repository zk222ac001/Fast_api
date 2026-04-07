from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import crud, schemas
from db import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.ItemResponse)
def create(item: schemas.Item, db: Session = Depends(get_db)):
    return crud.create_item(db, item)

@router.get("/", response_model=list[schemas.ItemResponse])
def read_all(db: Session = Depends(get_db)):
    return crud.get_items(db)

@router.get("/{item_id}")
def read_one(item_id: int, db: Session = Depends(get_db)):
    return crud.get_item(db, item_id)

@router.delete("/{item_id}")
def delete(item_id: int, db: Session = Depends(get_db)):
    return crud.delete_item(db, item_id)