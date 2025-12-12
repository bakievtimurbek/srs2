from sqlalchemy import Column, Integer, String, Boolean, Text
from sqlalchemy.orm import relationship
from ..database import Base


class Book(Base):
    __tablename__ = "books"

    id_book = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False, index=True)
    author = Column(String, nullable=False, index=True)
    year = Column(Integer, nullable=True)
    genre = Column(String, nullable=True, index=True)
    isbn = Column(String, unique=True, nullable=True)
    description = Column(Text, nullable=True)
    image_url = Column(String, nullable=True)
    is_offline = Column(Boolean, default=False)

    # Relationships
    copies = relationship("BookCopy", back_populates="book", cascade="all, delete-orphan")
