from sqlalchemy import Column, Integer, ForeignKey, UniqueConstraint
from app.db import Base

class BookingSeat(Base):
    __tablename__ = "booking_seats"

    id = Column(Integer, primary_key=True)
    booking_id = Column(Integer, ForeignKey("bookings.id"), nullable=False)
    seat_id = Column(Integer, ForeignKey("seats.id"), nullable=False)

    __table_args__ = (
        UniqueConstraint("seat_id", name="uq_seat_booking"),
    )
