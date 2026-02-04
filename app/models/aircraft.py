from sqlalchemy import Column, Integer, String
from app.db import Base

class Aircraft(Base):
    __tablename__ = "aircrafts"

    id = Column(Integer, primary_key=True)
    model = Column(String, nullable=False)
    total_seats = Column(Integer, nullable=False)
