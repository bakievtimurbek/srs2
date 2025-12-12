from sqlalchemy import Column, Integer, ForeignKey, DateTime, String
from sqlalchemy.orm import relationship
from datetime import datetime
from ..database import Base


class Issue(Base):
    __tablename__ = "issues"

    id_issue = Column(Integer, primary_key=True, index=True)
    id_user = Column(Integer, ForeignKey("users.id_user", ondelete="CASCADE"), nullable=False)
    id_copy = Column(Integer, ForeignKey("book_copies.id_copy", ondelete="CASCADE"), nullable=False)
    issue_date = Column(DateTime, default=datetime.utcnow)
    return_date = Column(DateTime, nullable=True)
    status = Column(String, default="Active")  # Active, Returned

    # Relationships
    user = relationship("User", back_populates="issues")
    copy = relationship("BookCopy", back_populates="issues")
    fines = relationship("Fine", back_populates="issue", cascade="all, delete-orphan")
