from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


# ==========================================================
# Add Item To Cart
# ==========================================================

class AddToCartRequest(BaseModel):
    product_id: int = Field(..., gt=0)
    quantity: int = Field(..., gt=0)


# ==========================================================
# Update Cart Quantity
# ==========================================================

class UpdateCartItemRequest(BaseModel):
    quantity: int = Field(..., gt=0)


# ==========================================================
# Remove Item
# ==========================================================

class RemoveCartItemRequest(BaseModel):
    product_id: int = Field(..., gt=0)


# ==========================================================
# Cart Item Response
# ==========================================================

class CartItemResponse(BaseModel):
    id: int
    product_id: int
    product_name: str
    vendor_id: int
    quantity: int
    unit_price: Decimal
    subtotal: Decimal

    model_config = ConfigDict(from_attributes=True)


# ==========================================================
# Cart Response
# ==========================================================

class CartResponse(BaseModel):
    id: int
    customer_id: int

    items: list[CartItemResponse]

    total_items: int

    total_amount: Decimal

    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ==========================================================
# Checkout Request
# ==========================================================

class CheckoutRequest(BaseModel):
    shipping_address: str = Field(
        ...,
        min_length=10,
        max_length=500,
    )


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