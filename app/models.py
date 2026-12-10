from datetime import datetime, timezone

from sqlalchemy import (
    CheckConstraint,
    Column,
    DateTime,
    ForeignKey,
    ForeignKeyConstraint,
    Integer,
    Numeric,
    String,
    UniqueConstraint,
    and_,
)
from sqlalchemy.orm import relationship, foreign

from app.database import Base


def utcnow():
    return datetime.now(timezone.utc)


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False, unique=True)
    password_hash = Column(String(255), nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        default=utcnow,
        nullable=False
    )

    recipients = relationship(
        "Recipient",
        back_populates="customer",
        cascade="all, delete-orphan"
    )

    transfers = relationship(
        "Transfer",
        back_populates="customer"
    )


class Recipient(Base):
    __tablename__ = "recipients"

    __table_args__ = (
        UniqueConstraint("customer_id", "account_number"),
        UniqueConstraint("id", "customer_id"),
    )

    id = Column(Integer, primary_key=True, index=True)

    customer_id = Column(
        Integer,
        ForeignKey("customers.id", ondelete="CASCADE"),
        nullable=False
    )

    full_name = Column(String(100), nullable=False)
    account_number = Column(String(50), nullable=False)

    created_at = Column(DateTime(timezone=True), default=utcnow, nullable=False)

    customer = relationship(
        "Customer",
        back_populates="recipients"
    )

    transfers = relationship(
    "Transfer",
    back_populates="recipient",
    primaryjoin=lambda: and_(
        Recipient.id == foreign(Transfer.recipient_id),
        Recipient.customer_id == Transfer.customer_id
    )
)
class Transfer(Base):
    __tablename__ = "transfers"

    __table_args__ = (
        CheckConstraint(
            "amount BETWEEN 10 AND 1000",
            name="ck_amount_range"
        ),
        CheckConstraint(
            "fee >= 2",
            name="ck_minimum_fee"
        ),
        CheckConstraint(
            "total = amount + fee",
            name="ck_total"
        ),
        CheckConstraint(
            "status IN ('PENDING', 'PAID', 'FAILED', 'CANCELLED')",
            name="ck_transfer_status"
        ),
        ForeignKeyConstraint(
            ["recipient_id", "customer_id"],
            ["recipients.id", "recipients.customer_id"]
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    customer_id = Column(
        Integer,
        ForeignKey("customers.id"),
        nullable=False
    )

    recipient_id = Column(Integer, nullable=False)

    amount = Column(Numeric(12, 2), nullable=False)
    fee = Column(Numeric(12, 2), nullable=False)
    total = Column(Numeric(12, 2), nullable=False)

    status = Column(
        String(20),
        nullable=False,
        default="PENDING"
    )

    created_at = Column(DateTime(timezone=True), default=utcnow, nullable=False)

    customer = relationship(
        "Customer",
        back_populates="transfers"
    )

    recipient = relationship(
    "Recipient",
    back_populates="transfers",
    primaryjoin=lambda: and_(
        Recipient.id == foreign(Transfer.recipient_id),
        Recipient.customer_id == Transfer.customer_id
    )
)