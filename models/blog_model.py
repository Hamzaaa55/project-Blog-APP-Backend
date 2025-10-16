# models/blog_model.py
from sqlalchemy import Column, Integer, Text, ARRAY, String, Date, ForeignKey # ForeignKey import karein
from database.database import Base
import datetime

class BlogInfo(Base):
    __tablename__ = "blog" 

    id = Column(Integer, primary_key=True, index=True)
    heading = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    date = Column(Date, default=datetime.date.today)
    imageUrl = Column(String, nullable=True)
    readTime = Column(String, nullable=True)
    tags = Column(ARRAY(Text))

    # Yeh line 'blog' table ko 'categories' table se link kar rahi hai
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)