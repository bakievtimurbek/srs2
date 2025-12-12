from sqlalchemy import Column, Integer, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime, timedelta
from ..database import Base


class Reservation(Base):
    __tablename__ = "reservations"

    id_reservation = Column(Integer, primary_key=True, index=True)
    id_user = Column(Integer, ForeignKey("users.id_user", ondelete="CASCADE"), nullable=False)
    id_copy = Column(Integer, ForeignKey("book_copies.id_copy", ondelete="CASCADE"), nullable=False)
    reservation_date = Column(DateTime, default=datetime.utcnow)
    expiration_date = Column(DateTime, default=lambda: datetime.utcnow() + timedelta(days=7))

    # Relationships
    user = relationship("User", back_populates="reservations")
    copy = relationship("BookCopy", back_populates="reservations")
