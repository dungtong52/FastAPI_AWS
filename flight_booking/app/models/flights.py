from app.models.base import Base
from sqlalchemy import String, Numeric, CheckConstraint, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from decimal import Decimal

class Flight(Base):
    __tablename__ = "flights"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    from_airport_id: Mapped[int] = mapped_column(ForeignKey("airports.id"), nullable=False, index=True)
    to_airport_id: Mapped[int] = mapped_column(ForeignKey("airports.id"), nullable=False, index=True)
    departure_time: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2), CheckConstraint("price > 0"), nullable=False)