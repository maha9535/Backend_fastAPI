from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from .. import models, schemas, database

router = APIRouter(prefix="/caterers", tags=["Caterers"])

@router.get("/", response_model=List[schemas.CatererResponse])
def get_caterers(cuisine: Optional[str] = None, db: Session = Depends(database.get_db)):
    query = db.query(models.Caterer)
    if cuisine and cuisine != "all":
        query = query.filter(models.Caterer.cuisine_type == cuisine)
    return query.all()