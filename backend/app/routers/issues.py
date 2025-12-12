from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
from ..database import get_db
from ..models.issue import Issue
from ..models.book_copy import BookCopy, CopyStatus
from ..models.user import User
from ..schemas.issue import IssueCreate, IssueUpdate, IssueResponse
from ..security.dependencies import get_current_admin, get_current_user

router = APIRouter(prefix="/issues", tags=["Issues"])


@router.get("/", response_model=List[IssueResponse])
def get_issues(
    skip: int = 0,
    limit: int = 100,
    user_id: int = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all issues (admin sees all, users see their own)"""
    query = db.query(Issue)
    
    # If not admin, only show own issues
    if current_user.role.value != "admin":
        query = query.filter(Issue.id_user == current_user.id_user)
    elif user_id:
        query = query.filter(Issue.id_user == user_id)
    
    issues = query.offset(skip).limit(limit).all()
    return issues


@router.get("/{issue_id}", response_model=IssueResponse)
def get_issue(
    issue_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get issue by ID"""
    issue = db.query(Issue).filter(Issue.id_issue == issue_id).first()
    if not issue:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Issue not found"
        )
    
    # Check permissions
    if current_user.role.value != "admin" and issue.id_user != current_user.id_user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this issue"
        )
    
    return issue


@router.post("/", response_model=IssueResponse, status_code=status.HTTP_201_CREATED)
def create_issue(
    issue_data: IssueCreate,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_admin)
):
    """Issue a book to a user (admin only)"""
    # Verify copy exists and is available
    copy = db.query(BookCopy).filter(BookCopy.id_copy == issue_data.id_copy).first()
    if not copy:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book copy not found"
        )
    
    if copy.status != CopyStatus.AVAILABLE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Book copy is not available"
        )
    
    # Create issue
    new_issue = Issue(**issue_data.model_dump())
    db.add(new_issue)
    
    # Update copy status
    copy.status = CopyStatus.ISSUED
    
    db.commit()
    db.refresh(new_issue)
    return new_issue


@router.put("/{issue_id}/return", response_model=IssueResponse)
def return_book(
    issue_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_admin)
):
    """Return a book (admin only)"""
    issue = db.query(Issue).filter(Issue.id_issue == issue_id).first()
    if not issue:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Issue not found"
        )
    
    if issue.status == "Returned":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Book already returned"
        )
    
    # Update issue
    issue.return_date = datetime.utcnow()
    issue.status = "Returned"
    
    # Update copy status
    copy = db.query(BookCopy).filter(BookCopy.id_copy == issue.id_copy).first()
    if copy:
        copy.status = CopyStatus.AVAILABLE
    
    db.commit()
    db.refresh(issue)
    return issue


@router.delete("/{issue_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_issue(
    issue_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_admin)
):
    """Delete issue (admin only)"""
    issue = db.query(Issue).filter(Issue.id_issue == issue_id).first()
    if not issue:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Issue not found"
        )
    
    db.delete(issue)
    db.commit()
    return None
