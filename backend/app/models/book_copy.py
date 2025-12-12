from sqlalchemy import Column, Integer, String, ForeignKey, Enum
from sqlalchemy.orm import relationship
import enum
from ..database import Base


class CopyStatus(str, enum.Enum):
    AVAILABLE = "Available"
    ISSUED = "Issued"


class BookCopy(Base):
    __tablename__ = "book_copies"

    id_copy = Column(Integer, primary_key=True, index=True)
    id_book = Column(Integer, ForeignKey("books.id_book", ondelete="CASCADE"), nullable=False)
    inventory_code = Column(String, unique=True, nullable=False, index=True)
    status = Column(Enum(CopyStatus), default=CopyStatus.AVAILABLE, nullable=False)

    # Relationships
    book = relationship("Book", back_populates="copies")
    issues = relationship("Issue", back_populates="copy", cascade="all, delete-orphan")
    reservations = relationship("Reservation", back_populates="copy", cascade="all, delete-orphan")
