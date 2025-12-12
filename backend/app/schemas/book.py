from pydantic import BaseModel
from typing import Optional


class BookBase(BaseModel):
    title: str
    author: str
    year: Optional[int] = None
    genre: Optional[str] = None
    isbn: Optional[str] = None
    description: Optional[str] = None
    image_url: Optional[str] = None
    is_offline: bool = False


class BookCreate(BookBase):
    pass


class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    year: Optional[int] = None
    genre: Optional[str] = None
    isbn: Optional[str] = None
    description: Optional[str] = None
    image_url: Optional[str] = None
    is_offline: Optional[bool] = None


class BookResponse(BookBase):
    id_book: int

    class Config:
        from_attributes = True
