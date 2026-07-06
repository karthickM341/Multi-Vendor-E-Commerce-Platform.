from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


# ==========================================================
# Create Product
# ==========================================================

class ProductCreate(BaseModel):
    category_id: int = Field(..., gt=0)

    name: str = Field(
        ...,
        min_length=2,
        max_length=255,
    )

    description: str | None = Field(
        default=None,
        max_length=2000,
    )

    price: Decimal = Field(..., gt=0)

    stock: int = Field(..., ge=0)

    image_url: str | None = None

    sku: str | None = Field(
        default=None,
        max_length=100,
    )


# ==========================================================
# Update Product
# ==========================================================

class ProductUpdate(BaseModel):
    category_id: int | None = None

    name: str | None = Field(
        default=None,
        min_length=2,
        max_length=255,
    )

    description: str | None = Field(
        default=None,
        max_length=2000,
    )

    price: Decimal | None = Field(
        default=None,
        gt=0,
    )

    stock: int | None = Field(
        default=None,
        ge=0,
    )

    image_url: str | None = None

    sku: str | None = Field(
        default=None,
        max_length=100,
    )

    is_active: bool | None = None


# ==========================================================
# Update Product Stock
# ==========================================================

class ProductStockUpdate(BaseModel):
    stock: int = Field(..., ge=0)


# ==========================================================
# Product Response
# ==========================================================

class ProductResponse(BaseModel):
    id: int

    vendor_id: int

    category_id: int

    name: str

    description: str | None

    price: Decimal

    stock: int

    image_url: str | None

    sku: str | None

    is_active: bool

    created_at: datetime

    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ==========================================================
# Product List Response
# ==========================================================

class ProductListResponse(BaseModel):
    total: int

    page: int

    limit: int

    products: list[ProductResponse]


# ==========================================================
# Product Search
# ==========================================================

class ProductSearchResponse(BaseModel):
    keyword: str

    total: int

    products: list[ProductResponse]


# ==========================================================
# Generic Message
# ==========================================================

class MessageResponse(BaseModel):
    message: str