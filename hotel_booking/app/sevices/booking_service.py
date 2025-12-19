from app.repositories.booking_repo import BookingRepo
from app.models.booking import Booking

class BookingService:
    def __init__(self, booking_repo: BookingRepo):
        self.booking_repo = booking_repo

    async def book_room(self, data):
        booking = Booking(**data)
        return await self.booking_repo.create_booking(booking)