# app/main.py
from fastapi import FastAPI
from routes.blog_routes import router as BlogRouter
from routes.category_routes import router as CategoryRouter
from database.database import Base, engine
from models.blog_model import BlogInfo
from models.category_model import CategoryInfo


app = FastAPI(title="Blog API with Categories")

@app.get("/")
def read_root():
    """Simple root endpoint to welcome users"""
    return {"message": "Welcome to the Blog API!"}

# Create all tables if they don't exist
# Yeh line ab BlogInfo aur CategoryInfo dono tables bana degi
Base.metadata.create_all(bind=engine)

# Register blog routes
app.include_router(BlogRouter, prefix="/api", tags=["Blogs"])

# Register new category routes
app.include_router(CategoryRouter, prefix="/api", tags=["Categories"])