from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models.reservation import Reservation
from ..models.book_copy import BookCopy, CopyStatus
from ..models.user import User
from ..schemas.reservation import ReservationCreate, ReservationResponse
from ..security.dependencies import get_current_user

router = APIRouter(prefix="/reservations", tags=["Reservations"])


@router.get("/", response_model=List[ReservationResponse])
def get_reservations(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get reservations (admin sees all, users see their own)"""
    query = db.query(Reservation)
    
    # If not admin, only show own reservations
    if current_user.role.value != "admin":
        query = query.filter(Reservation.id_user == current_user.id_user)
    
    reservations = query.offset(skip).limit(limit).all()
    return reservations


@router.get("/{reservation_id}", response_model=ReservationResponse)
def get_reservation(
    reservation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get reservation by ID"""
    reservation = db.query(Reservation).filter(
        Reservation.id_reservation == reservation_id
    ).first()
    if not reservation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Reservation not found"
        )
    
    # Check permissions
    if current_user.role.value != "admin" and reservation.id_user != current_user.id_user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this reservation"
        )
    
    return reservation


@router.post("/", response_model=ReservationResponse, status_code=status.HTTP_201_CREATED)
def create_reservation(
    reservation_data: ReservationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new reservation"""
    # Verify copy exists
    copy = db.query(BookCopy).filter(BookCopy.id_copy == reservation_data.id_copy).first()
    if not copy:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book copy not found"
        )
    
    # Check if already reserved by this user
    existing_reservation = db.query(Reservation).filter(
        Reservation.id_user == current_user.id_user,
        Reservation.id_copy == reservation_data.id_copy
    ).first()
    if existing_reservation:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="You already have a reservation for this book"
        )
    
    # Create reservation (allow reservations even if book is currently issued)
    new_reservation = Reservation(
        id_user=current_user.id_user,
        id_copy=reservation_data.id_copy
    )
    db.add(new_reservation)
    db.commit()
    db.refresh(new_reservation)
    return new_reservation


@router.delete("/{reservation_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_reservation(
    reservation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Cancel a reservation"""
    reservation = db.query(Reservation).filter(
        Reservation.id_reservation == reservation_id
    ).first()
    if not reservation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Reservation not found"
        )
    
    # Check permissions
    if current_user.role.value != "admin" and reservation.id_user != current_user.id_user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to cancel this reservation"
        )
    
    db.delete(reservation)
    db.commit()
    return None
