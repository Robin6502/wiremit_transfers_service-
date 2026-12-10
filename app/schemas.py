from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field


class RecipientCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    account_number: str = Field(..., min_length=1, max_length=50)


class RecipientOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    account_number: str
    created_at: datetime


class TransferCreate(BaseModel):
    recipient_id: int
    amount: Decimal = Field(..., ge=10, le=1000, decimal_places=2)


class TransferOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    recipient_id: int
    amount: Decimal
    fee: Decimal
    total: Decimal
    status: str
    created_at: datetime


class FeeQuote(BaseModel):
    amount: Decimal
    fee: Decimal
    total: Decimal