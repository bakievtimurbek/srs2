from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models.book_copy import BookCopy, CopyStatus
from ..models.book import Book
from ..models.user import User
from ..schemas.book_copy import BookCopyCreate, BookCopyUpdate, BookCopyResponse
from ..security.dependencies import get_current_admin

router = APIRouter(prefix="/copies", tags=["Book Copies"])


@router.get("/", response_model=List[BookCopyResponse])
def get_copies(
    skip: int = 0,
    limit: int = 100,
    book_id: int = None,
    status_filter: CopyStatus = None,
    db: Session = Depends(get_db)
):
    """Get all book copies with optional filters"""
    query = db.query(BookCopy)
    
    if book_id:
        query = query.filter(BookCopy.id_book == book_id)
    
    if status_filter:
        query = query.filter(BookCopy.status == status_filter)
    
    copies = query.offset(skip).limit(limit).all()
    return copies


@router.get("/{copy_id}", response_model=BookCopyResponse)
def get_copy(copy_id: int, db: Session = Depends(get_db)):
    """Get book copy by ID"""
    copy = db.query(BookCopy).filter(BookCopy.id_copy == copy_id).first()
    if not copy:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book copy not found"
        )
    return copy


@router.post("/", response_model=BookCopyResponse, status_code=status.HTTP_201_CREATED)
def create_copy(
    copy_data: BookCopyCreate,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_admin)
):
    """Create a new book copy (admin only)"""
    # Verify book exists
    book = db.query(Book).filter(Book.id_book == copy_data.id_book).first()
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )
    
    # Check if inventory code already exists
    existing_copy = db.query(BookCopy).filter(
        BookCopy.inventory_code == copy_data.inventory_code
    ).first()
    if existing_copy:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inventory code already exists"
        )
    
    new_copy = BookCopy(**copy_data.model_dump())
    db.add(new_copy)
    db.commit()
    db.refresh(new_copy)
    return new_copy


@router.put("/{copy_id}", response_model=BookCopyResponse)
def update_copy(
    copy_id: int,
    copy_update: BookCopyUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_admin)
):
    """Update book copy (admin only)"""
    copy = db.query(BookCopy).filter(BookCopy.id_copy == copy_id).first()
    if not copy:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book copy not found"
        )
    
    update_data = copy_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(copy, field, value)
    
    db.commit()
    db.refresh(copy)
    return copy


@router.delete("/{copy_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_copy(
    copy_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_admin)
):
    """Delete book copy (admin only)"""
    copy = db.query(BookCopy).filter(BookCopy.id_copy == copy_id).first()
    if not copy:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book copy not found"
        )
    
    db.delete(copy)
    db.commit()
    return None
