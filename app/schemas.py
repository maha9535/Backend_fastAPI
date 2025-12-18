from pydantic import BaseModel, EmailStr
from typing import Optional, List

# Service Schemas
class ServiceCreate(BaseModel):
    name: str
    description: str
    base_price: float

class ServiceResponse(ServiceCreate):
    id: int
    class Config:
        from_attributes = True

# Caterer Schemas
class CatererBase(BaseModel):
    business_name: str
    location: str
    cuisine_type: str
    base_price: float
    image_url: Optional[str] = None

class CatererResponse(CatererBase):
    id: int
    rating: float
    class Config:
        from_attributes = True

# Booking Schemas
class BookingCreate(BaseModel):
    customer_name: str
    customer_email: EmailStr
    event_date: str
    guest_count: int
    caterer_id: int
    service_id: int

class BookingResponse(BookingCreate):
    id: int
    class Config:
        from_attributes = True