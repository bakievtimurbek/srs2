from pydantic import BaseModel
from datetime import datetime


class ReservationBase(BaseModel):
    id_user: int
    id_copy: int


class ReservationCreate(ReservationBase):
    pass


class ReservationResponse(ReservationBase):
    id_reservation: int
    reservation_date: datetime
    expiration_date: datetime

    class Config:
        from_attributes = True
