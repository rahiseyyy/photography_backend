from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import SessionLocal
from models.message import Message
from schemas.message import MessageCreate

router = APIRouter(prefix="/contact", tags=["Contact"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def send_message(msg: MessageCreate, db: Session = Depends(get_db)):
    message = Message(**msg.dict())
    db.add(message)
    db.commit()
    return {"message": "Message saved"}
