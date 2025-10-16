# schemas/blog_schema.py
from pydantic import BaseModel
from typing import List, Optional
from datetime import date

# Request body ke liye (jab naya blog banayenge)
class BlogCreate(BaseModel):
    heading: str
    description: str
    imageUrl: Optional[str] = None
    readTime: Optional[str] = None
    tags: List[str]
    category_id: int  

# Response body ke liye (jab API se blog fetch karenge)
class Blog(BaseModel):
    id: int
    heading: str
    description: str
    date: date
    imageUrl: Optional[str] = None
    readTime: Optional[str] = None
    tags: List[str]
    category_id: int 

    class Config:
        from_attributes = True