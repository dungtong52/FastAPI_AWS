from sqlalchemy.ext.asyncio import AsyncSession
from app.models.booking import Booking

class BookingRepo:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_booking(self, booking: Booking) -> Booking:
        self.db.add(booking)
        await self.db.commit()
        await self.db.refresh(booking)
        return booking