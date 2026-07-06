from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.core.permissions import (
    customer_required,
    admin_required,
)

from app.schemas.payment import (
    PaymentRequest,
    PaymentResponse,
    PaymentStatusResponse,
    MessageResponse,
)

from app.services.payment_service import PaymentService


router = APIRouter(
    prefix="/payments",
    tags=["Payments"],
)


# -------------------------------------------------------------------
# Make Payment
# -------------------------------------------------------------------

@router.post(
    "/pay",
    response_model=PaymentResponse,
    status_code=status.HTTP_200_OK,
)
def make_payment(
    payment: PaymentRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Simulate payment for an order.

    Only customers can pay for their own orders.
    """

    customer_required(current_user)

    result = PaymentService.process_payment(
        db=db,
        customer_id=current_user.id,
        payment_data=payment,
    )

    if not result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Payment failed.",
        )

    return result


# -------------------------------------------------------------------
# Payment Status
# -------------------------------------------------------------------

@router.get(
    "/{order_id}",
    response_model=PaymentStatusResponse,
)
def payment_status(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Get payment status for an order.
    """

    payment = PaymentService.get_payment_status(
        db=db,
        order_id=order_id,
        current_user=current_user,
    )

    if not payment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Payment not found.",
        )

    return payment


# -------------------------------------------------------------------
# Customer Payment History
# -------------------------------------------------------------------

@router.get(
    "/history/me",
    response_model=list[PaymentResponse],
)
def my_payments(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Customer payment history.
    """

    customer_required(current_user)

    return PaymentService.get_customer_payments(
        db=db,
        customer_id=current_user.id,
    )


# -------------------------------------------------------------------
# Retry Payment
# -------------------------------------------------------------------

@router.post(
    "/retry/{order_id}",
    response_model=PaymentResponse,
)
def retry_payment(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Retry failed payment.
    """

    customer_required(current_user)

    payment = PaymentService.retry_payment(
        db=db,
        customer_id=current_user.id,
        order_id=order_id,
    )

    if not payment:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unable to retry payment.",
        )

    return payment


# -------------------------------------------------------------------
# Admin Payment History
# -------------------------------------------------------------------

@router.get(
    "/admin/all",
    response_model=list[PaymentResponse],
)
def all_payments(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Admin can view every payment.
    """

    admin_required(current_user)

    return PaymentService.get_all_payments(db)


# -------------------------------------------------------------------
# Delete Payment Record (Optional)
# -------------------------------------------------------------------

@router.delete(
    "/{payment_id}",
    response_model=MessageResponse,
)
def delete_payment(
    payment_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Admin deletes a payment record.
    """

    admin_required(current_user)

    deleted = PaymentService.delete_payment(
        db=db,
        payment_id=payment_id,
    )

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Payment not found.",
        )

    return MessageResponse(
        message="Payment record deleted successfully."
    )