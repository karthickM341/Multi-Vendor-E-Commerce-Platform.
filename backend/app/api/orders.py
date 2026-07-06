from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.core.permissions import (
    customer_required,
    vendor_required,
    admin_required,
)

from app.schemas.order import (
    CreateOrderRequest,
    OrderResponse,
    OrderStatusUpdate,
    MessageResponse,
)

from app.services.order_service import OrderService


router = APIRouter(
    prefix="/orders",
    tags=["Orders"],
)


# ---------------------------------------------------------------------
# Checkout
# ---------------------------------------------------------------------

@router.post(
    "/checkout",
    response_model=list[OrderResponse],
    status_code=status.HTTP_201_CREATED,
)
def checkout(
    checkout_data:  CreateOrderRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Checkout customer's cart.

    If products belong to multiple vendors,
    the service layer will automatically split
    them into separate vendor-specific orders.
    """

    customer_required(current_user)

    return OrderService.checkout(
        db=db,
        customer_id=current_user.id,
        checkout_data=checkout_data,
    )


# ---------------------------------------------------------------------
# Customer Orders
# ---------------------------------------------------------------------

@router.get(
    "/my-orders",
    response_model=list[OrderResponse],
)
def my_orders(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Customer order history.
    """

    customer_required(current_user)

    return OrderService.get_customer_orders(
        db=db,
        customer_id=current_user.id,
    )


# ---------------------------------------------------------------------
# Vendor Orders
# ---------------------------------------------------------------------

@router.get(
    "/vendor",
    response_model=list[OrderResponse],
)
def vendor_orders(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Vendor can only view orders
    related to their own products.
    """

    vendor_required(current_user)

    return OrderService.get_vendor_orders(
        db=db,
        vendor_user_id=current_user.id,
    )


# ---------------------------------------------------------------------
# Admin Orders
# ---------------------------------------------------------------------

@router.get(
    "/",
    response_model=list[OrderResponse],
)
def all_orders(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Admin can view all orders.
    """

    admin_required(current_user)

    return OrderService.get_all_orders(db)


# ---------------------------------------------------------------------
# Get Order By ID
# ---------------------------------------------------------------------

@router.get(
    "/{order_id}",
    response_model=OrderResponse,
)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Order details.

    Access:
    - Customer (own order)
    - Vendor (own order)
    - Admin
    """

    order = OrderService.get_order_by_id(
        db=db,
        order_id=order_id,
        current_user=current_user,
    )

    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found.",
        )

    return order


# ---------------------------------------------------------------------
# Update Order Status
# ---------------------------------------------------------------------

@router.put(
    "/{order_id}/status",
    response_model=MessageResponse,
)
def update_status(
    order_id: int,
    status_data: OrderStatusUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Vendor updates shipping status.

    Allowed examples:

    Pending
    Paid
    Shipped
    Delivered
    Cancelled
    """

    vendor_required(current_user)

    updated = OrderService.update_order_status(
        db=db,
        order_id=order_id,
        vendor_user_id=current_user.id,
        status=status_data.status,
    )

    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found.",
        )

    return MessageResponse(
        message="Order status updated successfully."
    )


# ---------------------------------------------------------------------
# Cancel Order
# ---------------------------------------------------------------------

@router.put(
    "/{order_id}/cancel",
    response_model=MessageResponse,
)
def cancel_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Customer cancels own order
    if it has not been shipped.
    """

    customer_required(current_user)

    cancelled = OrderService.cancel_order(
        db=db,
        customer_id=current_user.id,
        order_id=order_id,
    )

    if not cancelled:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unable to cancel order.",
        )

    return MessageResponse(
        message="Order cancelled successfully."
    )