
from datetime import datetime, timezone
from decimal import Decimal

from sqlalchemy import (
    DateTime,
    ForeignKey,
    Integer,
    Numeric,
    String,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class Vendor(Base):
    __tablename__ = "vendors"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, index=True
    )
    vendor_id: Mapped[str] = mapped_column(
        String(50), unique=True, nullable=False
    )
    vendor_name: Mapped[str] = mapped_column(
        String(200), nullable=False
    )
    email: Mapped[str] = mapped_column(
        String(255), nullable=False
    )

    invoices: Mapped[list["Invoice"]] = relationship(
        back_populates="vendor"
    )


class Invoice(Base):
    __tablename__ = "invoices"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, index=True
    )
    invoice_number: Mapped[str] = mapped_column(
        String(100), unique=True, nullable=False
    )
    vendor_id: Mapped[int] = mapped_column(
        ForeignKey("vendors.id"), nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    vendor: Mapped["Vendor"] = relationship(
        back_populates="invoices"
    )
    invoice_items: Mapped[list["InvoiceItem"]] = relationship(
        back_populates="invoice",
        cascade="all, delete-orphan",
    )


class InvoiceItem(Base):
    __tablename__ = "invoice_items"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, index=True
    )
    invoice_id: Mapped[int] = mapped_column(
        ForeignKey("invoices.id"), nullable=False
    )
    material_name: Mapped[str] = mapped_column(
        String(200), nullable=False
    )
    quantity: Mapped[int] = mapped_column(
        Integer, nullable=False
    )
    unit_price: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), nullable=False
    )

    invoice: Mapped["Invoice"] = relationship(
        back_populates="invoice_items"
    )
