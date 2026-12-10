from contextlib import asynccontextmanager
from decimal import Decimal

from fastapi import FastAPI, Query

from app import models, schemas
from app.database import Base, engine
from app.fees import calculate_fee
from app.routers import recipients, transfers


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Transfers Service", lifespan=lifespan)
app.include_router(recipients.router)
app.include_router(transfers.router)


@app.get("/fees", response_model=schemas.FeeQuote, tags=["fees"])
def quote_fee(amount: Decimal = Query(..., ge=10, le=1000, decimal_places=2)):
    fee = calculate_fee(amount)
    return schemas.FeeQuote(amount=amount, fee=fee, total=amount + fee)