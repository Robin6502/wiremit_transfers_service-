from fastapi import APIRouter, Depends

from app import schemas
from app.dependencies import get_current_customer


router = APIRouter(
    prefix="/customers",
    tags=["customers"]
)


# GET CURRENT CUSTOMER PROFILE

@router.get(
    "/me",
    response_model=schemas.CustomerOut
)
def get_customer_profile(
    current_customer=Depends(get_current_customer)
):
    return current_customer