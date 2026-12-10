from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app import crud, schemas
from app.auth import verify_password, create_access_token
from app.database import get_db
from app.dependencies import get_current_customer


router = APIRouter(
    prefix="/auth",
    tags=["authentication"]
)


# CUSTOMER REGISTRATION

@router.post(
    "/register",
    response_model=schemas.CustomerOut,
    status_code=status.HTTP_201_CREATED
)
def register_customer(
    data: schemas.CustomerCreate,
    db: Session = Depends(get_db)
):
    existing_customer = crud.get_customer_by_email(
        db,
        data.email
    )

    if existing_customer:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    return crud.create_customer(db, data)


# CUSTOMER LOGIN

@router.post("/login", response_model=schemas.Token)
def login_customer(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    customer = crud.get_customer_by_email(
        db,
        form_data.username
    )

    if not customer or not verify_password(
        form_data.password,
        customer.password_hash
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    access_token = create_access_token(customer.id)

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# CURRENT CUSTOMER PROFILE

@router.get(
    "/me",
    response_model=schemas.CustomerOut
)
def get_my_profile(
    current_customer = Depends(get_current_customer)
):
    return current_customer