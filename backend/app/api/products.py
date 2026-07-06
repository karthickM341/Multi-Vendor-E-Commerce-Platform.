from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.core.permissions import (
    admin_required,
    vendor_required,
)

from app.schemas.product import (
    ProductCreate,
    ProductUpdate,
    ProductResponse,
    ProductListResponse,
    ProductStockUpdate,
    MessageResponse,
)

from app.services.product_service import ProductService


router = APIRouter(
    prefix="/products",
    tags=["Products"],
)


# ---------------------------------------------------------------------
# Create Product
# ---------------------------------------------------------------------

@router.post(
    "/",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Vendor creates a new product.
    """

    vendor_required(current_user)

    return ProductService.create_product(
        db=db,
        vendor_user_id=current_user.id,
        product=product,
    )


# ---------------------------------------------------------------------
# Get All Products
# ---------------------------------------------------------------------

@router.get(
    "/",
    response_model=ProductListResponse,
)
def get_products(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    search: Optional[str] = None,
    category_id: Optional[int] = None,
    db: Session = Depends(get_db),
):
    """
    Public product listing with pagination,
    search and category filter.
    """

    return ProductService.get_products(
        db=db,
        page=page,
        limit=limit,
        search=search,
        category_id=category_id,
    )


# ---------------------------------------------------------------------
# Product Details
# ---------------------------------------------------------------------

@router.get(
    "/{product_id}",
    response_model=ProductResponse,
)
def get_product(
    product_id: int,
    db: Session = Depends(get_db),
):
    """
    Get single product details.
    """

    product = ProductService.get_product(
        db=db,
        product_id=product_id,
    )

    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found.",
        )

    return product


# ---------------------------------------------------------------------
# Vendor Products
# ---------------------------------------------------------------------

@router.get(
    "/vendor/me",
    response_model=list[ProductResponse],
)
def my_products(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Vendor views own products.
    """

    vendor_required(current_user)

    return ProductService.get_vendor_products(
        db=db,
        vendor_user_id=current_user.id,
    )


# ---------------------------------------------------------------------
# Update Product
# ---------------------------------------------------------------------

@router.put(
    "/{product_id}",
    response_model=ProductResponse,
)
def update_product(
    product_id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Vendor updates own product.
    """

    vendor_required(current_user)

    updated = ProductService.update_product(
        db=db,
        vendor_user_id=current_user.id,
        product_id=product_id,
        product=product,
    )

    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found.",
        )

    return updated


# ---------------------------------------------------------------------
# Update Stock
# ---------------------------------------------------------------------

@router.patch(
    "/{product_id}/stock",
    response_model=MessageResponse,
)
def update_stock(
    product_id: int,
    stock: ProductStockUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Vendor updates product stock.
    """

    vendor_required(current_user)

    updated = ProductService.update_stock(
        db=db,
        vendor_user_id=current_user.id,
        product_id=product_id,
        stock=stock.stock,
    )

    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found.",
        )

    return MessageResponse(
        message="Stock updated successfully."
    )


# ---------------------------------------------------------------------
# Delete Product
# ---------------------------------------------------------------------

@router.delete(
    "/{product_id}",
    response_model=MessageResponse,
)
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Vendor deletes own product.
    Admin can delete any product.
    """

    if current_user.role == "ADMIN":

        deleted = ProductService.admin_delete_product(
            db=db,
            product_id=product_id,
        )

    else:

        vendor_required(current_user)

        deleted = ProductService.delete_product(
            db=db,
            vendor_user_id=current_user.id,
            product_id=product_id,
        )

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found.",
        )

    return MessageResponse(
        message="Product deleted successfully."
    )