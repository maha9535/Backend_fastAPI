from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import models, schemas, database

router = APIRouter(prefix="/services", tags=["Services"])

# POST: Create a new service type (e.g., adding "Anniversary Catering")
@router.post("/")
def create_service(services: schemas.ServiceCreate, db: Session = Depends(database.get_db)):
    # Check your models.py to ensure you have a Service table first!
    new_service = models.Service(**services.dict())
    db.add(new_service)
    db.commit()
    db.refresh(new_service)
    return new_service