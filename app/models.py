from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.sql import func
from .database import Base

class Caterer(Base):
    __tablename__ = "caterers"
    id = Column(Integer, primary_key=True, index=True)
    business_name = Column(String, nullable=False)
    location = Column(String)
    cuisine_type = Column(String) 
    base_price = Column(Float)
    rating = Column(Float, default=4.5)
    image_url = Column(String)

class Service(Base):
    __tablename__ = "services"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True)
    description = Column(String)
    base_price = Column(Float)

class Booking(Base):
    __tablename__ = "bookings"
    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String, nullable=False)
    customer_email = Column(String, nullable=False)
    event_date = Column(String)
    guest_count = Column(Integer)
    
    # Foreign Keys
    caterer_id = Column(Integer, ForeignKey("caterers.id"))
    service_id = Column(Integer, ForeignKey("services.id"))
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())