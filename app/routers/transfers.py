from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/transfers", tags=["transfers"])


@router.post("", response_model=schemas.TransferOut, status_code=201)
def create_transfer(data: schemas.TransferCreate, db: Session = Depends(get_db)):
    if crud.get_recipient(db, data.recipient_id) is None:
        raise HTTPException(status_code=404, detail="Recipient not found")
    return crud.create_transfer(db, data)


@router.get("", response_model=list[schemas.TransferOut])
def list_transfers(db: Session = Depends(get_db)):
    return crud.list_transfers(db)


@router.get("/{transfer_id}", response_model=schemas.TransferOut)
def get_transfer(transfer_id: int, db: Session = Depends(get_db)):
    transfer = crud.get_transfer(db, transfer_id)
    if transfer is None:
        raise HTTPException(status_code=404, detail="Transfer not found")
    return transfer