from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db
from app.dependencies import get_current_customer


router = APIRouter(
    prefix="/transfers",
    tags=["transfers"]
)


# CREATE TRANSFER

@router.post(
    "",
    response_model=schemas.TransferOut,
    status_code=status.HTTP_201_CREATED
)
def create_transfer(
    data: schemas.TransferCreate,
    current_customer=Depends(get_current_customer),
    db: Session = Depends(get_db)
):
    try:
        return crud.create_transfer(
            db,
            current_customer.id,
            data
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )


# LIST CUSTOMER TRANSFERS

@router.get(
    "",
    response_model=list[schemas.TransferOut]
)
def list_transfers(
    current_customer=Depends(get_current_customer),
    db: Session = Depends(get_db)
):
    return crud.list_transfers(
        db,
        current_customer.id
    )


# GET SINGLE TRANSFER

@router.get(
    "/{transfer_id}",
    response_model=schemas.TransferOut
)
def get_transfer(
    transfer_id: int,
    current_customer=Depends(get_current_customer),
    db: Session = Depends(get_db)
):
    transfer = crud.get_transfer(
        db,
        current_customer.id,
        transfer_id
    )

    if transfer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Transfer not found"
        )

    return transfer