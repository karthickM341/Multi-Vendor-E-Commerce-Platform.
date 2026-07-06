from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


# ==========================================================
# Create Category
# ==========================================================

class CategoryCreate(BaseModel):
    name: str = Field(
        ...,
        min_length=2,
        max_length=100,
    )

    description: str | None = Field(
        default=None,
        max_length=500,
    )


# ==========================================================
# Update Category
# ==========================================================

class CategoryUpdate(BaseModel):
    name: str | None = Field(
        default=None,
        min_length=2,
        max_length=100,
    )

    description: str | None = Field(
        default=None,
        max_length=500,
    )

    is_active: bool | None = None


# ==========================================================
# Category Response
# ==========================================================

class CategoryResponse(BaseModel):
    id: int
    name: str
    description: str | None
    is_active: bool

    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ==========================================================
# Category List Response
# ==========================================================

class CategoryListResponse(BaseModel):
    total: int
    categories: list[CategoryResponse]


# ==========================================================
# Generic Message
# ==========================================================

class MessageResponse(BaseModel):
    message: str