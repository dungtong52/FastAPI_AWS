from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.sevices.booking_service import BookingService
from app.repositories.booking_repo import BookingRepo
from app.schema.booking import BookingCreate, BookingResponse

router = APIRouter(prefix="/bookings", tags=["bookings"])

# Create a new booking
@router.post("/")
async def create_booking(
    payload: BookingCreate,
    db: AsyncSession = Depends(get_db)
):
    service = BookingService(BookingRepo(db))
    return await service.book_room(payload.model_dump())