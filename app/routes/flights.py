from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.flight import Flight
from app.models.booking import Booking
from app.auth.deps import get_current_user

router = APIRouter()

@router.get("/flights")
def list_flights(db: Session = Depends(get_db)):
    return db.query(Flight).all()

@router.post("/flights/{flight_id}/book")
def book_flight(flight_id: str, user=Depends(get_current_user), db: Session = Depends(get_db)):
    flight = db.get(Flight, flight_id)
    if flight.seats_available < 1:
        raise Exception("No seats available")

    flight.seats_available -= 1
    booking = Booking(user_id=user["sub"], flight_id=flight_id)

    db.add(booking)
    db.commit()
    return booking