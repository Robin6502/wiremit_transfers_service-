from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/recipients", tags=["recipients"])


@router.post("", response_model=schemas.RecipientOut, status_code=201)
def create_recipient(data: schemas.RecipientCreate, db: Session = Depends(get_db)):
    return crud.create_recipient(db, data)


@router.get("", response_model=list[schemas.RecipientOut])
def list_recipients(db: Session = Depends(get_db)):
    return crud.list_recipients(db)


@router.get("/{recipient_id}", response_model=schemas.RecipientOut)
def get_recipient(recipient_id: int, db: Session = Depends(get_db)):
    recipient = crud.get_recipient(db, recipient_id)
    if recipient is None:
        raise HTTPException(status_code=404, detail="Recipient not found")
    return recipient