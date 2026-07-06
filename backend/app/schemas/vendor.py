from datetime import datetime
from decimal import Decimal
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


# ==========================================================
# Vendor Status
# ==========================================================

class VendorStatus(str, Enum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"


# ==========================================================
# Create Vendor
# ==========================================================

class VendorCreate(BaseModel):
    shop_name: str = Field(
        ...,
        min_length=3,
        max_length=150,
    )

    shop_description: str | None = Field(
        default=None,
        max_length=1000,
    )

    shop_logo: str | None = None

    phone: str | None = Field(
        default=None,
        max_length=20,
    )

    address: str | None = Field(
        default=None,
        max_length=500,
    )


# ==========================================================
# Update Vendor
# ==========================================================

class VendorUpdate(BaseModel):
    shop_name: str | None = Field(
        default=None,
        min_length=3,
        max_length=150,
    )

    shop_description: str | None = Field(
        default=None,
        max_length=1000,
    )

    shop_logo: str | None = None

    phone: str | None = Field(
        default=None,
        max_length=20,
    )

    address: str | None = Field(
        default=None,
        max_length=500,
    )


# ==========================================================
# Vendor Response
# ==========================================================

class VendorResponse(BaseModel):
    id: int

    user_id: int

    shop_name: str

    shop_description: str | None

    shop_logo: str | None

    phone: str | None

    address: str | None

    status: VendorStatus

    is_active: bool

    created_at: datetime

    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )


# ==========================================================
# Vendor Dashboard
# ==========================================================

class VendorDashboardResponse(BaseModel):
    vendor_id: int

    total_products: int

    total_orders: int

    total_sales: Decimal

    pending_orders: int

    paid_orders: int

    shipped_orders: int

    delivered_orders: int


# ==========================================================
# Vendor List
# ==========================================================

class VendorListResponse(BaseModel):
    total_vendors: int

    vendors: list[VendorResponse]


# ==========================================================
# Vendor Approval
# ==========================================================

class VendorApproval(BaseModel):
    status: VendorStatus


# ==========================================================
# Generic Message
# ==========================================================

class MessageResponse(BaseModel):
    message: str