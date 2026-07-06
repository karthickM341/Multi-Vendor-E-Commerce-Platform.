from datetime import datetime
from decimal import Decimal
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


# ==========================================================
# Payment Status
# ==========================================================

class PaymentStatus(str, Enum):
    PENDING = "PENDING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"
    REFUNDED = "REFUNDED"


# ==========================================================
# Payment Method
# ==========================================================

class PaymentMethod(str, Enum):
    CARD = "CARD"
    UPI = "UPI"
    NET_BANKING = "NET_BANKING"
    WALLET = "WALLET"
    CASH_ON_DELIVERY = "CASH_ON_DELIVERY"


# ==========================================================
# Payment Request
# ==========================================================

class PaymentRequest(BaseModel):
    order_id: int = Field(..., gt=0)

    payment_method: PaymentMethod


# ==========================================================
# Payment Response
# ==========================================================

class PaymentResponse(BaseModel):
    id: int

    order_id: int

    transaction_id: str

    amount: Decimal

    payment_method: PaymentMethod

    status: PaymentStatus

    gateway_response: str | None = None

    paid_at: datetime | None = None

    created_at: datetime

    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ==========================================================
# Payment Status Response
# ==========================================================

class PaymentStatusResponse(BaseModel):
    order_id: int

    payment_status: PaymentStatus

    transaction_id: str | None = None

    amount: Decimal

    payment_method: PaymentMethod | None = None

    paid_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)


# ==========================================================
# Payment History
# ==========================================================

class PaymentHistoryResponse(BaseModel):
    total_payments: int

    payments: list[PaymentResponse]


# ==========================================================
# Retry Payment
# ==========================================================

class RetryPaymentRequest(BaseModel):
    order_id: int = Field(..., gt=0)


# ==========================================================
# Generic Message
# ==========================================================

class MessageResponse(BaseModel):
    message: str