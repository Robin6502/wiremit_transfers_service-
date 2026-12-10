from contextlib import asynccontextmanager
from decimal import Decimal

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

from app import models, schemas
from app.database import Base, engine
from app.fees import calculate_fee
from app.routers import customers, recipients, transfers, auth


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Wiremit Transfer Service",
    description="A REST API for managing customers, recipients and money transfers.",
    version="1.0.0",
    lifespan=lifespan
)


# CORS CONFIGURATION
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# REGISTER API ROUTERS
app.include_router(auth.router)
app.include_router(customers.router)
app.include_router(recipients.router)
app.include_router(transfers.router)


# FEE CALCULATION ENDPOINT
@app.get(
    "/fees",
    response_model=schemas.FeeQuote,
    tags=["fees"]
)
def quote_fee(
    amount: Decimal = Query(..., ge=10, le=1000, decimal_places=2)
):
    fee = calculate_fee(amount)

    return schemas.FeeQuote(
        amount=amount,
        fee=fee,
        total=amount + fee
    )