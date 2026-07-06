from datetime import datetime
from enum import Enum

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Enum as SqlEnum,
    ForeignKey,
    Integer,
    String,
    Text,
)

from sqlalchemy.orm import relationship

from app.core.database import Base


# ==========================================================
# Vendor Status
# ==========================================================

class VendorStatus(str, Enum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"


# ==========================================================
# Vendor Model
# ==========================================================

class Vendor(Base):
    __tablename__ = "vendors"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    user_id = Column(
        Integer,
        ForeignKey(
            "users.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        unique=True,
    )

    shop_name = Column(
        String(150),
        nullable=False,
        unique=True,
        index=True,
    )

    shop_description = Column(
        Text,
        nullable=True,
    )

    shop_logo = Column(
        String(500),
        nullable=True,
    )

    phone = Column(
        String(20),
        nullable=True,
    )

    address = Column(
        Text,
        nullable=True,
    )

    status = Column(
        SqlEnum(VendorStatus),
        default=VendorStatus.PENDING,
        nullable=False,
    )

    is_active = Column(
        Boolean,
        default=True,
        nullable=False,
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False,
    )

    # ======================================================
    # Relationships
    # ======================================================

    user = relationship(
        "User",
        back_populates="vendor",
    )

    products = relationship(
        "Product",
        back_populates="vendor",
        cascade="all, delete-orphan",
    )

    orders = relationship(
        "Order",
        back_populates="vendor",
        cascade="all, delete-orphan",
    )

    # ======================================================
    # String Representation
    # ======================================================

    def __repr__(self):
        return (
            f"<Vendor(id={self.id}, "
            f"shop='{self.shop_name}', "
            f"status='{self.status.value}')>"
        )