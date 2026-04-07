# Used for request/response validation
from pydantic import BaseModel

# Input schema (POST request)
class Item(BaseModel):
    name: str
    price: float

# Output schema (includes DB ID)
class ItemResponse(Item):
    id: int

    class Config:
        from_attributes = True