# routes/category_routes.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database.database import SessionLocal
from models.category_model import CategoryInfo
from schemas.category_schema import CategoryCreate, Category
from typing import List
from schemas.blog_schema import Blog
from models.blog_model import BlogInfo

router = APIRouter()

# Dependency for database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Add a new category 
@router.post("/add-category", response_model=Category, status_code=status.HTTP_201_CREATED)
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    """Add a new category to the database"""
    new_category = CategoryInfo(**category.model_dump())
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category

# Get all categories 
@router.get("/categories", response_model=List[Category])
def get_all_categories(db: Session = Depends(get_db)):
    """Retrieve all categories from the database"""
    categories = db.query(CategoryInfo).all()
    return categories

@router.get("/categories/{category_id}",response_model=Category)
def get_category_by_id(category_id: int, db: Session = Depends(get_db)):
    """Retrieve a single category by its ID"""
    category = db.query(CategoryInfo).filter(CategoryInfo.id == category_id).first()
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Category with ID {category_id} not found"
        )
    return category


# Update Category
@router.put("/categories/{category_id}", response_model=Category)
def update_category(category_id: int, updated_category: CategoryCreate, db: Session = Depends(get_db)):
    """Update an existing category by its ID"""
    category_query = db.query(CategoryInfo).filter(CategoryInfo.id == category_id)
    category = category_query.first()

    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Category with ID {category_id} not found"
        )
    
    category_query.update(updated_category.model_dump(), synchronize_session=False)
    db.commit()
    return category_query.first()

# Delete Category
@router.delete("/categories/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(category_id: int, db: Session = Depends(get_db)):
    """Delete a category by its ID"""
    category = db.query(CategoryInfo).filter(CategoryInfo.id == category_id).first()
    
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Category with ID {category_id} not found"
        )
    
    db.delete(category)
    db.commit()
    return

# Get Blogs with Category
@router.get("/{category_id}/blogs", response_model=List[Blog], tags=["Categories"])
def get_blogs_by_category(category_id: int, db: Session = Depends(get_db)):
    """Retrieve all blogs belonging to a specific category"""
    
    # Pehle check karein ke category mojood hai ya nahi
    category = db.query(CategoryInfo).filter(CategoryInfo.id == category_id).first()
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Category with ID {category_id} not found"
        )
    
    # Us category se jurray saare blogs fetch karein
    blogs = db.query(BlogInfo).filter(BlogInfo.category_id == category_id).all()
    return blogs