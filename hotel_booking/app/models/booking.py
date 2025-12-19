from sqlalchemy import ForeignKey, Date
from sqlalchemy.orm import Mapped, mapped_column
from app.models.base import Base
from datetime import date

class Booking(Base):
    __tablename__ = "bookings"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    room_id: Mapped[int] = mapped_column(ForeignKey("rooms.id"), nullable=False)
    check_in_date: Mapped[date] = mapped_column(nullable=False)
    check_out_date: Mapped[date] = mapped_column(nullable=False)