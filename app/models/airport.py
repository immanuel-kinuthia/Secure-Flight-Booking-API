from sqlalchemy import Column, Integer, String
from app.db import Base

class Airport(Base):
    __tablename__ = "airports"

    id = Column(Integer, primary_key=True)
    code = Column(String(3), unique=True, nullable=False)  # e.g. JFK
    name = Column(String, nullable=False)
    city = Column(String, nullable=False)
    country = Column(String, nullable=False)
