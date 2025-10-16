# schemas/category_schema.py
from pydantic import BaseModel
from typing import Optional

# Request body ke liye
class CategoryCreate(BaseModel):
    title: str
    desc: str
    img: Optional[str] = None

# Response body ke liye
class Category(BaseModel):
    id: int
    title: str
    desc: str
    img: Optional[str] = None

    class Config:
        from_attributes = True