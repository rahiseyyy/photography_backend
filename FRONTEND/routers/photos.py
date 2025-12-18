from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import SessionLocal
from models.photo import Photo
from schemas.photo import PhotoCreate

router = APIRouter(prefix="/photos", tags=["Photos"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/add")
def add_photo(photo: PhotoCreate, db: Session = Depends(get_db)):
    new_photo = Photo(**photo.dict())
    db.add(new_photo)
    db.commit()
    return {"message": "Photo saved"}

@router.get("/")
def get_photos(db: Session = Depends(get_db)):
    return db.query(Photo).all()
