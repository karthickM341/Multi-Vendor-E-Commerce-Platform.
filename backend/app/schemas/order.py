from datetime import datetime
from decimal import Decimal
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


# ==========================================================
# Enums
# ==========================================================

class OrderStatus(str, Enum):
    PENDING = "PENDING"
    PAID = "PAID"
    SHIPPED = "SHIPPED"
    DELIVERED = "DELIVERED"
    CANCELLED = "CANCELLED"


class PaymentStatus(str, Enum):
    PENDING = "PENDING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"


# ==========================================================
# Order Item
# ==========================================================

class OrderItemResponse(BaseModel):
    id: int
    product_id: int
    product_name: str
    quantity: int
    unit_price: Decimal
    subtotal: Decimal

    model_config = ConfigDict(from_attributes=True)


# ==========================================================
# Create Order
# ==========================================================

class CreateOrderRequest(BaseModel):
    shipping_address: str = Field(
        ...,
        min_length=10,
        max_length=500,
    )


# ==========================================================
# Update Order Status
# ==========================================================

class OrderStatusUpdate(BaseModel):
    status: OrderStatus


# ==========================================================
# Order Response
# ==========================================================

class OrderResponse(BaseModel):
    id: int

    customer_id: int

    vendor_id: int

    total_amount: Decimal

    status: OrderStatus

    payment_status: PaymentStatus

    shipping_address: str

    created_at: datetime

    updated_at: datetime

    items: list[OrderItemResponse]

    model_config = ConfigDict(from_attributes=True)


# ==========================================================
# Order List
# ==========================================================

class OrderListResponse(BaseModel):
    total_orders: int

    orders: list[OrderResponse]


# ==========================================================
# Checkout Response
# ==========================================================

class CheckoutResponse(BaseModel):
    message: str

    order_ids: list[int]

    total_orders: int

    total_amount: Decimal


# ==========================================================
# Generic Message
# ==========================================================

class MessageResponse(BaseModel):
    message: str