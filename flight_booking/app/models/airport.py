from app.models.base import Base
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

class Airport(Base):
    __tablename__ = "airports"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    code: Mapped[str] = mapped_column(String(10), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    city: Mapped[str] = mapped_column(String(255), nullable=False)