from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.core.permissions import customer_required

from app.schemas.cart import (
    AddToCartRequest,
    UpdateCartItemRequest,
    CartResponse,
    MessageResponse,
)

from app.services.cart_service import CartService


router = APIRouter(
    prefix="/cart",
    tags=["Cart"]
)


# ---------------------------------------------------------------------
# Get Customer Cart
# ---------------------------------------------------------------------

@router.get(
    "/",
    response_model=CartResponse
)
def get_cart(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Get logged-in customer's cart.
    """

    customer_required(current_user)

    return CartService.get_cart(
        db=db,
        customer_id=current_user.id
    )


# ---------------------------------------------------------------------
# Add Product To Cart
# ---------------------------------------------------------------------

@router.post(
    "/add",
    response_model=MessageResponse,
    status_code=status.HTTP_201_CREATED
)
def add_to_cart(
    cart_item:  AddToCartRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Add a product to the cart.
    """

    customer_required(current_user)

    CartService.add_to_cart(
        db=db,
        customer_id=current_user.id,
        cart_item=cart_item,
    )

    return MessageResponse(
        message="Product added to cart successfully."
    )


# ---------------------------------------------------------------------
# Update Cart Quantity
# ---------------------------------------------------------------------

@router.put(
    "/update/{product_id}",
    response_model=MessageResponse
)
def update_cart_item(
    product_id: int,
    item: UpdateCartItemRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Update quantity of a product in cart.
    """

    customer_required(current_user)

    updated = CartService.update_cart_item(
        db=db,
        customer_id=current_user.id,
        product_id=product_id,
        quantity=item.quantity,
    )

    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found in cart."
        )

    return MessageResponse(
        message="Cart updated successfully."
    )


# ---------------------------------------------------------------------
# Remove Product
# ---------------------------------------------------------------------

@router.delete(
    "/remove/{product_id}",
    response_model=MessageResponse
)
def remove_cart_item(
    product_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Remove a product from cart.
    """

    customer_required(current_user)

    deleted = CartService.remove_cart_item(
        db=db,
        customer_id=current_user.id,
        product_id=product_id,
    )

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found in cart."
        )

    return MessageResponse(
        message="Item removed successfully."
    )


# ---------------------------------------------------------------------
# Clear Cart
# ---------------------------------------------------------------------

@router.delete(
    "/clear",
    response_model=MessageResponse
)
def clear_cart(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Remove all items from customer's cart.
    """

    customer_required(current_user)

    CartService.clear_cart(
        db=db,
        customer_id=current_user.id,
    )

    return MessageResponse(
        message="Cart cleared successfully."
    )