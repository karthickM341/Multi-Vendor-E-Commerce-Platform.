from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


# ==========================================================
# Create Review
# ==========================================================

class ReviewCreate(BaseModel):
    product_id: int = Field(..., gt=0)

    rating: int = Field(
        ...,
        ge=1,
        le=5,
    )

    comment: str | None = Field(
        default=None,
        max_length=1000,
    )


# ==========================================================
# Update Review
# ==========================================================

class ReviewUpdate(BaseModel):
    rating: int | None = Field(
        default=None,
        ge=1,
        le=5,
    )

    comment: str | None = Field(
        default=None,
        max_length=1000,
    )


# ==========================================================
# Review Response
# ==========================================================

class ReviewResponse(BaseModel):
    id: int

    customer_id: int

    product_id: int

    rating: int

    comment: str | None

    created_at: datetime

    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )


# ==========================================================
# Product Review List
# ==========================================================

class ProductReviewResponse(BaseModel):
    total_reviews: int

    average_rating: float

    reviews: list[ReviewResponse]


# ==========================================================
# Product Rating
# ==========================================================

class ProductRatingResponse(BaseModel):
    product_id: int

    average_rating: float

    total_reviews: int


# ==========================================================
# Generic Message
# ==========================================================

class MessageResponse(BaseModel):
    message: str