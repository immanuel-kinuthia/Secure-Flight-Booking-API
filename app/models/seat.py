from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.db import Base

class Seat(Base):
    __tablename__ = "seats"

    id = Column(Integer, primary_key=True)
    aircraft_id = Column(Integer, ForeignKey("aircrafts.id"), nullable=False)

    seat_number = Column(String, nullable=False)  # e.g. 12A
    class_type = Column(String, nullable=False)   # economy/business
    is_active = Column(Boolean, default=True)

    aircraft = relationship("Aircraft")
