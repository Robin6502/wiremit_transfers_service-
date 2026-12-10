from sqlalchemy.orm import Session

from app import models, schemas
from app.auth import hash_password
from app.fees import calculate_fee


# CUSTOMER OPERATIONS

def create_customer(
    db: Session,
    data: schemas.CustomerCreate
) -> models.Customer:

    customer = models.Customer(
        full_name=data.full_name,
        email=data.email,
        password_hash=hash_password(data.password)
    )

    db.add(customer)
    db.commit()
    db.refresh(customer)

    return customer


def get_customer(
    db: Session,
    customer_id: int
) -> models.Customer | None:

    return db.get(models.Customer, customer_id)


def get_customer_by_email(
    db: Session,
    email: str
) -> models.Customer | None:

    return (
        db.query(models.Customer)
        .filter(models.Customer.email == email)
        .first()
    )


# RECIPIENT OPERATIONS

def create_recipient(
    db: Session,
    customer_id: int,
    data: schemas.RecipientCreate
) -> models.Recipient:

    customer = get_customer(db, customer_id)

    if not customer:
        raise ValueError("Customer not found")

    recipient = models.Recipient(
        customer_id=customer_id,
        full_name=data.full_name,
        account_number=data.account_number
    )

    db.add(recipient)
    db.commit()
    db.refresh(recipient)

    return recipient


def list_recipients(
    db: Session,
    customer_id: int
) -> list[models.Recipient]:

    return (
        db.query(models.Recipient)
        .filter(models.Recipient.customer_id == customer_id)
        .order_by(models.Recipient.id)
        .all()
    )


def get_recipient(
    db: Session,
    customer_id: int,
    recipient_id: int
) -> models.Recipient | None:

    return (
        db.query(models.Recipient)
        .filter(
            models.Recipient.id == recipient_id,
            models.Recipient.customer_id == customer_id
        )
        .first()
    )


# TRANSFER OPERATIONS

def create_transfer(
    db: Session,
    customer_id: int,
    data: schemas.TransferCreate
) -> models.Transfer:

    recipient = get_recipient(
        db,
        customer_id,
        data.recipient_id
    )

    if not recipient:
        raise ValueError("Recipient not found for this customer")

    fee = calculate_fee(data.amount)

    transfer = models.Transfer(
        customer_id=customer_id,
        recipient_id=data.recipient_id,
        amount=data.amount,
        fee=fee,
        total=data.amount + fee
    )

    db.add(transfer)
    db.commit()
    db.refresh(transfer)

    return transfer


def list_transfers(
    db: Session,
    customer_id: int
) -> list[models.Transfer]:

    return (
        db.query(models.Transfer)
        .filter(models.Transfer.customer_id == customer_id)
        .order_by(models.Transfer.id.desc())
        .all()
    )


def get_transfer(
    db: Session,
    customer_id: int,
    transfer_id: int
) -> models.Transfer | None:

    return (
        db.query(models.Transfer)
        .filter(
            models.Transfer.id == transfer_id,
            models.Transfer.customer_id == customer_id
        )
        .first()
    )