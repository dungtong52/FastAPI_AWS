from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.api.dependency import get_current_user, require_role
from app.models.bookings import Booking
from app.schemas.booking import BookingCreate, BookingRead
from app.models.users import User

router = APIRouter()

@router.post("/bookings", response_model=BookingRead, status_code=status.HTTP_201_CREATED)
async def create_booking(
    booking_in: BookingCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    booking = Booking(
        user_id=current_user.id,
        flight_id=booking_in.flight_id,
        passenger_name=booking_in.passenger_name,
        passenger_email=booking_in.passenger_email
    )

    db.add(booking)
    await db.commit()
    await db.refresh(booking)

    return booking