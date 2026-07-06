from datetime import datetime
from enum import Enum

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Enum as SqlEnum,
    Integer,
    String,
)

from sqlalchemy.orm import relationship

from app.core.database import Base


# ==========================================================
# User Roles
# ==========================================================

class UserRole(str, Enum):
    ADMIN = "ADMIN"
    VENDOR = "VENDOR"
    CUSTOMER = "CUSTOMER"


# ==========================================================
# User Model
# ==========================================================

class User(Base):
    __tablename__ = "users"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    full_name = Column(
        String(100),
        nullable=False,
    )

    email = Column(
        String(255),
        unique=True,
        nullable=False,
        index=True,
    )

    phone = Column(
        String(20),
        nullable=True,
    )

    password = Column(
        String(255),
        nullable=False,
    )

    role = Column(
        SqlEnum(UserRole),
        nullable=False,
        default=UserRole.CUSTOMER,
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

    # One Vendor Profile
    vendor = relationship(
        "Vendor",
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan",
    )

    # One Shopping Cart
    cart = relationship(
        "Cart",
        back_populates="customer",
        uselist=False,
        cascade="all, delete-orphan",
    )

    # Customer Orders
    orders = relationship(
        "Order",
        back_populates="customer",
        cascade="all, delete-orphan",
    )

    # Customer Reviews
    reviews = relationship(
        "Review",
        back_populates="customer",
        cascade="all, delete-orphan",
    )

    # ======================================================
    # String Representation
    # ======================================================

    def __repr__(self):
        return (
            f"<User(id={self.id}, "
            f"email='{self.email}', "
            f"role='{self.role.value}')>"
        )