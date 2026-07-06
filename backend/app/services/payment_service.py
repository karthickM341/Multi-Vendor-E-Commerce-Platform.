import random
import uuid
from datetime import datetime

from sqlalchemy.orm import Session

from app.models.order import OrderStatus, PaymentStatus as OrderPaymentStatus
from app.models.payment import (
    Payment,
    PaymentMethod,
    PaymentStatus,
)
from app.repositories.order_repository import OrderRepository
from app.repositories.payment_repository import PaymentRepository


class PaymentService:
    """
    Business logic for payment processing.
    """

    # ==========================================================
    # Make Payment
    # ==========================================================

    @staticmethod
    def make_payment(
        db: Session,
        order_id: int,
        payment_method: PaymentMethod,
    ):

        order = OrderRepository.get_order_by_id(
            db,
            order_id,
        )

        if not order:
            raise ValueError("Order not found.")

        if order.payment_status == OrderPaymentStatus.SUCCESS:
            raise ValueError("Order is already paid.")

        existing_payment = PaymentRepository.get_by_order_id(
            db,
            order_id,
        )

        if existing_payment:
            payment = existing_payment
        else:
            payment = Payment(
                order_id=order.id,
                transaction_id=f"TXN-{uuid.uuid4().hex[:10].upper()}",
                amount=order.total_amount,
                payment_method=payment_method,
            )

            PaymentRepository.create_payment(db, payment)

        # -------------------------------
        # Payment Simulation
        # -------------------------------

        success = random.choice([True, False])

        if success:

            payment.status = PaymentStatus.SUCCESS
            payment.gateway_response = "Payment Successful"
            payment.paid_at = datetime.utcnow()

            order.payment_status = OrderPaymentStatus.SUCCESS
            order.status = OrderStatus.PAID

        else:

            payment.status = PaymentStatus.FAILED
            payment.gateway_response = "Payment Failed"

            order.payment_status = OrderPaymentStatus.FAILED

        db.commit()

        return payment

    # ==========================================================
    # Payment Status
    # ==========================================================

    @staticmethod
    def payment_status(
        db: Session,
        order_id: int,
    ):

        payment = PaymentRepository.get_by_order_id(
            db,
            order_id,
        )

        if not payment:
            raise ValueError("Payment not found.")

        return payment

    # ==========================================================
    # Payment History
    # ==========================================================

    @staticmethod
    def payment_history(
        db: Session,
        current_user,
    ):

        return PaymentRepository.get_customer_payments(
            db,
            current_user.id,
        )

    # ==========================================================
    # Retry Failed Payment
    # ==========================================================

    @staticmethod
    def retry_payment(
        db: Session,
        order_id: int,
        payment_method: PaymentMethod,
    ):

        payment = PaymentRepository.get_by_order_id(
            db,
            order_id,
        )

        if not payment:
            raise ValueError("Payment not found.")

        if payment.status == PaymentStatus.SUCCESS:
            raise ValueError("Payment already completed.")

        payment.payment_method = payment_method
        payment.transaction_id = (
            f"TXN-{uuid.uuid4().hex[:10].upper()}"
        )

        success = random.choice([True, False])

        if success:

            payment.status = PaymentStatus.SUCCESS
            payment.gateway_response = "Retry Successful"
            payment.paid_at = datetime.utcnow()

            order = OrderRepository.get_order_by_id(
                db,
                order_id,
            )

            order.payment_status = OrderPaymentStatus.SUCCESS
            order.status = OrderStatus.PAID

        else:

            payment.status = PaymentStatus.FAILED
            payment.gateway_response = "Retry Failed"

        db.commit()

        return payment