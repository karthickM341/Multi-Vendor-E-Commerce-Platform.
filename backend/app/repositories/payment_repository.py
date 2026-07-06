from sqlalchemy import desc
from sqlalchemy.orm import Session

from app.models.payment import Payment


class PaymentRepository:
    """
    Repository for Payment database operations.
    """

    # ==========================================================
    # Create
    # ==========================================================

    @staticmethod
    def create_payment(
        db: Session,
        payment: Payment,
    ) -> Payment:
        """
        Save a new payment.
        """

        db.add(payment)
        db.flush()
        db.refresh(payment)

        return payment

    # ==========================================================
    # Read
    # ==========================================================

    @staticmethod
    def get_by_id(
        db: Session,
        payment_id: int,
    ) -> Payment | None:
        """
        Get payment by ID.
        """

        return (
            db.query(Payment)
            .filter(Payment.id == payment_id)
            .first()
        )

    @staticmethod
    def get_by_order_id(
        db: Session,
        order_id: int,
    ) -> Payment | None:
        """
        Get payment using order ID.
        """

        return (
            db.query(Payment)
            .filter(Payment.order_id == order_id)
            .first()
        )

    @staticmethod
    def get_by_transaction_id(
        db: Session,
        transaction_id: str,
    ) -> Payment | None:
        """
        Get payment using transaction ID.
        """

        return (
            db.query(Payment)
            .filter(
                Payment.transaction_id == transaction_id
            )
            .first()
        )

    @staticmethod
    def get_customer_payments(
        db: Session,
        customer_id: int,
    ) -> list[Payment]:
        """
        Get all payments of a customer.
        """

        return (
            db.query(Payment)
            .join(Payment.order)
            .filter(
                Payment.order.has(customer_id=customer_id)
            )
            .order_by(desc(Payment.created_at))
            .all()
        )

    @staticmethod
    def get_all_payments(
        db: Session,
    ) -> list[Payment]:
        """
        Get all payments.
        """

        return (
            db.query(Payment)
            .order_by(desc(Payment.created_at))
            .all()
        )

    # ==========================================================
    # Update
    # ==========================================================

    @staticmethod
    def update_payment(
        db: Session,
        payment: Payment,
    ) -> Payment:
        """
        Update payment.
        """

        db.flush()
        db.refresh(payment)

        return payment

    @staticmethod
    def update_status(
        db: Session,
        payment: Payment,
        status,
    ) -> Payment:
        """
        Update payment status.
        """

        payment.status = status

        db.flush()
        db.refresh(payment)

        return payment

    # ==========================================================
    # Delete
    # ==========================================================

    @staticmethod
    def delete_payment(
        db: Session,
        payment: Payment,
    ) -> None:
        """
        Delete payment.
        """

        db.delete(payment)
        db.flush()

    # ==========================================================
    # Statistics
    # ==========================================================

    @staticmethod
    def count_payments(
        db: Session,
    ) -> int:
        """
        Count all payments.
        """

        return db.query(Payment).count()

    @staticmethod
    def count_successful_payments(
        db: Session,
    ) -> int:
        """
        Count successful payments.
        """

        return (
            db.query(Payment)
            .filter(Payment.status == "SUCCESS")
            .count()
        )

    @staticmethod
    def count_failed_payments(
        db: Session,
    ) -> int:
        """
        Count failed payments.
        """

        return (
            db.query(Payment)
            .filter(Payment.status == "FAILED")
            .count()
        )