from pydantic import BaseModel
from typing import Optional


class FineBase(BaseModel):
    id_issue: int
    amount: float


class FineCreate(FineBase):
    pass


class FineUpdate(BaseModel):
    paid: Optional[bool] = None


class FineResponse(FineBase):
    id_fine: int
    paid: bool

    class Config:
        from_attributes = True
