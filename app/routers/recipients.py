from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db
from app.dependencies import get_current_customer


router = APIRouter(
    prefix="/recipients",
    tags=["recipients"]
)


# CREATE RECIPIENT

@router.post(
    "/",
    response_model=schemas.RecipientOut,
    status_code=status.HTTP_201_CREATED
)
def create_recipient(
    data: schemas.RecipientCreate,
    current_customer=Depends(get_current_customer),
    db: Session = Depends(get_db)
):
    try:
        return crud.create_recipient(
            db,
            current_customer.id,
            data
        )
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )


# LIST CUSTOMER RECIPIENTS

@router.get(
    "/",
    response_model=list[schemas.RecipientOut]
)
def list_recipients(
    current_customer=Depends(get_current_customer),
    db: Session = Depends(get_db)
):
    return crud.list_recipients(
        db,
        current_customer.id
    )


# GET SINGLE RECIPIENT

@router.get(
    "/{recipient_id}",
    response_model=schemas.RecipientOut
)
def get_recipient(
    recipient_id: int,
    current_customer=Depends(get_current_customer),
    db: Session = Depends(get_db)
):
    recipient = crud.get_recipient(
        db,
        current_customer.id,
        recipient_id
    )

    if recipient is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Recipient not found"
        )

    return recipient