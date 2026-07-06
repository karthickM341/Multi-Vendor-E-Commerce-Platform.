from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.review import Review
from app.models.user import UserRole


class ReviewService:
    """
    Business logic for Product Reviews.
    """

    # ==========================================================
    # Add Review
    # ==========================================================

    @staticmethod
    def add_review(
        db: Session,
        current_user,
        review_data,
    ):
        """
        Create a product review.
        """

        if current_user.role != UserRole.CUSTOMER:
            raise ValueError(
                "Only customers can add reviews."
            )

        existing = (
            db.query(Review)
            .filter(
                Review.customer_id == current_user.id,
                Review.product_id == review_data.product_id,
            )
            .first()
        )

        if existing:
            raise ValueError(
                "You have already reviewed this product."
            )

        review = Review(
            customer_id=current_user.id,
            product_id=review_data.product_id,
            rating=review_data.rating,
            comment=review_data.comment,
        )

        db.add(review)
        db.commit()
        db.refresh(review)

        return review

    # ==========================================================
    # Product Reviews
    # ==========================================================

    @staticmethod
    def get_product_reviews(
        db: Session,
        product_id: int,
    ):
        """
        Return all reviews of a product.
        """

        return (
            db.query(Review)
            .filter(
                Review.product_id == product_id
            )
            .all()
        )

    # ==========================================================
    # Average Rating
    # ==========================================================

    @staticmethod
    def get_average_rating(
        db: Session,
        product_id: int,
    ):
        """
        Return average rating.
        """

        average = (
            db.query(
                func.avg(Review.rating)
            )
            .filter(
                Review.product_id == product_id
            )
            .scalar()
        )

        total = (
            db.query(Review)
            .filter(
                Review.product_id == product_id
            )
            .count()
        )

        return {
            "product_id": product_id,
            "average_rating": round(
                average or 0,
                2,
            ),
            "total_reviews": total,
        }

    # ==========================================================
    # Update Review
    # ==========================================================

    @staticmethod
    def update_review(
        db: Session,
        current_user,
        review_id: int,
        review_data,
    ):
        """
        Update own review.
        """

        review = (
            db.query(Review)
            .filter(
                Review.id == review_id
            )
            .first()
        )

        if not review:
            raise ValueError(
                "Review not found."
            )

        if review.customer_id != current_user.id:
            raise ValueError(
                "Permission denied."
            )

        update_data = review_data.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(review, key, value)

        db.commit()
        db.refresh(review)

        return review

    # ==========================================================
    # Delete Review
    # ==========================================================

    @staticmethod
    def delete_review(
        db: Session,
        current_user,
        review_id: int,
    ):
        """
        Delete own review.
        """

        review = (
            db.query(Review)
            .filter(
                Review.id == review_id
            )
            .first()
        )

        if not review:
            raise ValueError(
                "Review not found."
            )

        if review.customer_id != current_user.id:
            raise ValueError(
                "Permission denied."
            )

        db.delete(review)
        db.commit()

        return {
            "message": "Review deleted successfully."
        }