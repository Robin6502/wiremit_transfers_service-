from sqlalchemy.orm import Session

from app import models, schemas
from app.fees import calculate_fee


def create_recipient(db: Session, data: schemas.RecipientCreate) -> models.Recipient:
    recipient = models.Recipient(**data.model_dump())
    db.add(recipient)
    db.commit()
    db.refresh(recipient)
    return recipient


def list_recipients(db: Session) -> list[models.Recipient]:
    return db.query(models.Recipient).order_by(models.Recipient.id).all()


def get_recipient(db: Session, recipient_id: int) -> models.Recipient | None:
    return db.get(models.Recipient, recipient_id)


def create_transfer(db: Session, data: schemas.TransferCreate) -> models.Transfer:
    fee = calculate_fee(data.amount)
    transfer = models.Transfer(
        recipient_id=data.recipient_id,
        amount=data.amount,
        fee=fee,
        total=data.amount + fee,
    )
    db.add(transfer)
    db.commit()
    db.refresh(transfer)
    return transfer


def list_transfers(db: Session) -> list[models.Transfer]:
    return db.query(models.Transfer).order_by(models.Transfer.id.desc()).all()


def get_transfer(db: Session, transfer_id: int) -> models.Transfer | None:
    return db.get(models.Transfer, transfer_id)