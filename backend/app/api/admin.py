from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.core.permissions import admin_required

from app.services.admin_service import AdminService

router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)


# ------------------------------------------------------------------
# Dashboard
# ------------------------------------------------------------------

@router.get("/dashboard")
def dashboard(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    admin_required(current_user)
    return AdminService.dashboard(db)


# ------------------------------------------------------------------
# Users
# ------------------------------------------------------------------

@router.get("/users")
def get_all_users(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    admin_required(current_user)
    return AdminService.get_all_users(db)


# ------------------------------------------------------------------
# Vendors
# ------------------------------------------------------------------

@router.get("/vendors")
def get_all_vendors(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    admin_required(current_user)
    return AdminService.get_all_vendors(db)


@router.put("/vendors/{vendor_id}/approve")
def approve_vendor(
    vendor_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    admin_required(current_user)

    vendor = AdminService.approve_vendor(db, vendor_id)

    if not vendor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vendor not found"
        )

    return {
        "message": "Vendor approved successfully",
        "vendor": vendor
    }


@router.put("/vendors/{vendor_id}/reject")
def reject_vendor(
    vendor_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    admin_required(current_user)

    vendor = AdminService.reject_vendor(db, vendor_id)

    if not vendor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vendor not found"
        )

    return {
        "message": "Vendor rejected successfully",
        "vendor": vendor
    }


# ------------------------------------------------------------------
# Products
# ------------------------------------------------------------------

@router.get("/products")
def get_all_products(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    admin_required(current_user)
    return AdminService.get_all_products(db)


@router.delete("/products/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    admin_required(current_user)

    deleted = AdminService.delete_product(db, product_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    return {
        "message": "Product deleted successfully"
    }


# ------------------------------------------------------------------
# Orders
# ------------------------------------------------------------------

@router.get("/orders")
def get_all_orders(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    admin_required(current_user)
    return AdminService.get_all_orders(db)


# ------------------------------------------------------------------
# Payments
# ------------------------------------------------------------------

@router.get("/payments")
def get_all_payments(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    admin_required(current_user)
    return AdminService.get_all_payments(db)