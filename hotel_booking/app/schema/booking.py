from datetime import date
from pydantic import BaseModel

class BookingCreate(BaseModel):
    user_id: int
    room_id: int
    check_in_date: date
    check_out_date: date

class BookingResponse(BookingCreate):
    id: int

    class Config:
        from_attribute = True