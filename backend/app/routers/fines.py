from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models.fine import Fine
from ..models.issue import Issue
from ..models.user import User
from ..schemas.fine import FineCreate, FineUpdate, FineResponse
from ..security.dependencies import get_current_admin, get_current_user

router = APIRouter(prefix="/fines", tags=["Fines"])


@router.get("/", response_model=List[FineResponse])
def get_fines(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get fines (admin sees all, users see their own)"""
    query = db.query(Fine).join(Issue)
    
    # If not admin, only show own fines
    if current_user.role.value != "admin":
        query = query.filter(Issue.id_user == current_user.id_user)
    
    fines = query.offset(skip).limit(limit).all()
    return fines


@router.get("/{fine_id}", response_model=FineResponse)
def get_fine(
    fine_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get fine by ID"""
    fine = db.query(Fine).filter(Fine.id_fine == fine_id).first()
    if not fine:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Fine not found"
        )
    
    # Check permissions
    if current_user.role.value != "admin":
        issue = db.query(Issue).filter(Issue.id_issue == fine.id_issue).first()
        if issue and issue.id_user != current_user.id_user:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to view this fine"
            )
    
    return fine


@router.post("/", response_model=FineResponse, status_code=status.HTTP_201_CREATED)
def create_fine(
    fine_data: FineCreate,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_admin)
):
    """Create a new fine (admin only)"""
    # Verify issue exists
    issue = db.query(Issue).filter(Issue.id_issue == fine_data.id_issue).first()
    if not issue:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Issue not found"
        )
    
    new_fine = Fine(**fine_data.model_dump())
    db.add(new_fine)
    db.commit()
    db.refresh(new_fine)
    return new_fine


@router.put("/{fine_id}", response_model=FineResponse)
def update_fine(
    fine_id: int,
    fine_update: FineUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_admin)
):
    """Update fine (typically to mark as paid) (admin only)"""
    fine = db.query(Fine).filter(Fine.id_fine == fine_id).first()
    if not fine:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Fine not found"
        )
    
    update_data = fine_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(fine, field, value)
    
    db.commit()
    db.refresh(fine)
    return fine


@router.delete("/{fine_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_fine(
    fine_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_admin)
):
    """Delete fine (admin only)"""
    fine = db.query(Fine).filter(Fine.id_fine == fine_id).first()
    if not fine:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Fine not found"
        )
    
    db.delete(fine)
    db.commit()
    return None
