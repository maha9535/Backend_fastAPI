from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas, database

router = APIRouter(prefix="/bookings", tags=["Bookings"])

# 1. GET: Fetch all bookings (Admin view)
# We add response_model so Swagger knows what the data looks like
@router.get("/", response_model=List[schemas.BookingResponse])
def get_all_bookings(db: Session = Depends(database.get_db)):
    return db.query(models.Booking).all()

# 2. POST: Create a new booking
@router.post("/")
def create_booking(booking: schemas.BookingCreate, db: Session = Depends(database.get_db)):
    # .dict() is deprecated in newer Pydantic, .model_dump() is preferred 
    # but .dict() still works for now
    new_booking = models.Booking(**booking.dict())
    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)
    return {"message": "Booking request received successfully!", "id": new_booking.id}

# 3. PUT: Update an existing booking
@router.put("/{booking_id}")
def update_booking(booking_id: int, updated_data: schemas.BookingCreate, db: Session = Depends(database.get_db)):
    booking_query = db.query(models.Booking).filter(models.Booking.id == booking_id)
    booking = booking_query.first()
    
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    
    # Update the fields with new data
    booking_query.update(updated_data.dict(), synchronize_session=False)
    db.commit()
    
    return {"message": "Booking updated successfully"}