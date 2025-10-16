# models/category_model.py
from sqlalchemy import Column, Integer, String, Text
from database.database import Base

class CategoryInfo(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False, unique=True)
    desc = Column(Text, nullable=False)
    img = Column(String, nullable=True) 