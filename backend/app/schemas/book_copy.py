from pydantic import BaseModel
from typing import Optional
from ..models.book_copy import CopyStatus


class BookCopyBase(BaseModel):
    id_book: int
    inventory_code: str
    status: CopyStatus = CopyStatus.AVAILABLE


class BookCopyCreate(BookCopyBase):
    pass


class BookCopyUpdate(BaseModel):
    status: Optional[CopyStatus] = None


class BookCopyResponse(BookCopyBase):
    id_copy: int

    class Config:
        from_attributes = True
