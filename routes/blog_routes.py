# routes/blog_routes.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database.database import SessionLocal
from models.blog_model import BlogInfo
# BlogCreate ab update ke liye bhi istemal hoga
from schemas.blog_schema import BlogCreate, Blog
from typing import List

router = APIRouter()

# Dependency for database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Add blog (Updated)
@router.post("/add-blog", response_model=Blog, status_code=status.HTTP_201_CREATED)
def create_blog(blog: BlogCreate, db: Session = Depends(get_db)):
    """Add a new blog post to the database"""
    new_blog = BlogInfo(
        heading=blog.heading,
        description=blog.description,
        imageUrl=blog.imageUrl,
        readTime=blog.readTime,
        tags=blog.tags,
        category_id=blog.category_id # >>> YEH NAYI LINE ADD HOGI <<<
    )
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

# Get all blogs (Yeh pehle se tha)
@router.get("/blogs", response_model=List[Blog])
def get_all_blogs(db: Session = Depends(get_db)):
    """Retrieve all blog posts from the database"""
    blogs = db.query(BlogInfo).all()
    return blogs

# Get blog by id (Yeh pehle se tha)
@router.get("/blogs/{blog_id}", response_model=Blog)
def get_blog_by_id(blog_id: int, db: Session = Depends(get_db)):
    """Retrieve a single blog post by its ID"""
    blog = db.query(BlogInfo).filter(BlogInfo.id == blog_id).first()
    if not blog:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Blog post with ID {blog_id} not found"
        )
    return blog

# >>> NAYA UPDATE FUNCTION <<<
@router.put("/blogs/{blog_id}", response_model=Blog)
def update_blog(blog_id: int, updated_blog: BlogCreate, db: Session = Depends(get_db)):
    """Update an existing blog post by its ID"""
    blog_query = db.query(BlogInfo).filter(BlogInfo.id == blog_id)
    blog = blog_query.first()

    if not blog:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Blog post with ID {blog_id} not found"
        )
    
    # Update the blog with new data
    blog_query.update(updated_blog.model_dump(), synchronize_session=False)
    db.commit()
    return blog_query.first()


# >>> NAYA DELETE FUNCTION <<<
@router.delete("/blogs/{blog_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_blog(blog_id: int, db: Session = Depends(get_db)):
    """Delete a blog post by its ID"""
    blog = db.query(BlogInfo).filter(BlogInfo.id == blog_id).first()

    if not blog:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Blog post with ID {blog_id} not found"
        )
    
    db.delete(blog)
    db.commit()
    # Standard practice is to return no content on successful delete
    return

# Just simple health check endpoint
@router.get("/health")
def health_check():
    """Simple health check endpoint"""
    return {"status": "ok"}