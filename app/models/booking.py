from sqlalchemy import Column, Integer, ForeignKey, DateTime, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db import Base

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    flight_id = Column(Integer, ForeignKey("flights.id"), nullable=False)

    status = Column(String, default="PENDING")  # PENDING, CONFIRMED, CANCELLED
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User")
    flight = relationship("Flight")
