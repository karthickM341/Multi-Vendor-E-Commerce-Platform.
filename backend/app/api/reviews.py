from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.core.permissions import (
    customer_required,
    admin_required,
)

from app.schemas.review import (
    ReviewCreate,
    ReviewUpdate,
    ReviewResponse,
    MessageResponse,
)

from app.services.review_service import ReviewService


router = APIRouter(
    prefix="/reviews",
    tags=["Reviews"],
)


# ------------------------------------------------------------------
# Create Review
# ------------------------------------------------------------------

@router.post(
    "/",
    response_model=ReviewResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_review(
    review: ReviewCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Customer adds a review for a purchased product.
    """

    customer_required(current_user)

    created_review = ReviewService.create_review(
        db=db,
        customer_id=current_user.id,
        review=review,
    )

    if not created_review:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unable to create review."
        )

    return created_review


# ------------------------------------------------------------------
# Get Reviews By Product
# ------------------------------------------------------------------

@router.get(
    "/product/{product_id}",
    response_model=list[ReviewResponse],
)
def get_product_reviews(
    product_id: int,
    db: Session = Depends(get_db),
):
    """
    Get all reviews for a product.
    """

    return ReviewService.get_product_reviews(
        db=db,
        product_id=product_id,
    )


# ------------------------------------------------------------------
# Get Review By ID
# ------------------------------------------------------------------

@router.get(
    "/{review_id}",
    response_model=ReviewResponse,
)
def get_review(
    review_id: int,
    db: Session = Depends(get_db),
):
    """
    Get review details.
    """

    review = ReviewService.get_review(
        db=db,
        review_id=review_id,
    )

    if not review:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Review not found."
        )

    return review


# ------------------------------------------------------------------
# Update Review
# ------------------------------------------------------------------

@router.put(
    "/{review_id}",
    response_model=ReviewResponse,
)
def update_review(
    review_id: int,
    review: ReviewUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Customer updates own review.
    """

    customer_required(current_user)

    updated_review = ReviewService.update_review(
        db=db,
        customer_id=current_user.id,
        review_id=review_id,
        review=review,
    )

    if not updated_review:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Review not found."
        )

    return updated_review


# ------------------------------------------------------------------
# Delete Review
# ------------------------------------------------------------------

@router.delete(
    "/{review_id}",
    response_model=MessageResponse,
)
def delete_review(
    review_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Customer deletes own review.
    Admin can delete any review.
    """

    if current_user.role == "ADMIN":

        deleted = ReviewService.admin_delete_review(
            db=db,
            review_id=review_id,
        )

    else:

        customer_required(current_user)

        deleted = ReviewService.delete_review(
            db=db,
            customer_id=current_user.id,
            review_id=review_id,
        )

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Review not found."
        )

    return MessageResponse(
        message="Review deleted successfully."
    )


# ------------------------------------------------------------------
# My Reviews
# ------------------------------------------------------------------

@router.get(
    "/customer/me",
    response_model=list[ReviewResponse],
)
def my_reviews(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Customer review history.
    """

    customer_required(current_user)

    return ReviewService.get_customer_reviews(
        db=db,
        customer_id=current_user.id,
    )


# ------------------------------------------------------------------
# Average Rating
# ------------------------------------------------------------------

@router.get("/product/{product_id}/rating")
def product_rating(
    product_id: int,
    db: Session = Depends(get_db),
):
    """
    Get average product rating.
    """

    return ReviewService.get_product_rating(
        db=db,
        product_id=product_id,
    )