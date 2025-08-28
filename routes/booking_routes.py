from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app import models, schemas, crud
from app.database import get_db

router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"]
)

# Get all bookings for a user
@router.get("/", response_model=List[schemas.BookingResponse])
def get_user_bookings(user_id: int, db: Session = Depends(get_db)):
    bookings = crud.get_user_bookings(db, user_id=user_id)
    if not bookings:
        raise HTTPException(status_code=404, detail="No bookings found for this user")
    return bookings

# Create a booking
@router.post("/", response_model=schemas.BookingResponse)
def create_booking(booking: schemas.BookingCreate, db: Session = Depends(get_db)):
    return crud.create_booking(db, booking)
