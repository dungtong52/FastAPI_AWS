from pydantic import BaseModel, EmailStr
from datetime import datetime

class BookingCreate(BaseModel):
    flight_id: int
    passenger_name: str
    passenger_email: EmailStr

class BookingRead(BaseModel):
    id: int
    user_id: int
    flight_id: int
    passenger_name: str
    passenger_email: EmailStr
    created_at: datetime

    model_config = {"from_attributes": True}

    