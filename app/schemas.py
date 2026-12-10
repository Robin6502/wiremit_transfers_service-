from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, EmailStr


# CUSTOMER SCHEMAS

class CustomerCreate(BaseModel):
    full_name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=128)

class CustomerOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    full_name: str
    email: str
    created_at: datetime

# AUTHENTICATION SCHEMAS

class CustomerLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    customer_id: int | None = None


# RECIPIENT SCHEMAS

class RecipientCreate(BaseModel):
    full_name: str = Field(..., min_length=1, max_length=100)
    account_number: str = Field(..., min_length=1, max_length=50)


class RecipientOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_id: int
    full_name: str
    account_number: str
    created_at: datetime


# TRANSFER SCHEMAS

class TransferCreate(BaseModel):
    recipient_id: int
    amount: Decimal = Field(
        ...,
        ge=10,
        le=1000,
        decimal_places=2
    )


class TransferOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_id: int
    recipient_id: int
    amount: Decimal
    fee: Decimal
    total: Decimal
    status: str
    created_at: datetime


# FEE QUOTE SCHEMA

class FeeQuote(BaseModel):
    amount: Decimal
    fee: Decimal
    total: Decimal