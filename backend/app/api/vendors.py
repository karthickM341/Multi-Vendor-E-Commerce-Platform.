from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.core.permissions import (
    admin_required,
    vendor_required,
)

from app.schemas.vendor import (
    VendorCreate,
    VendorUpdate,
    VendorResponse,
    VendorDashboardResponse,
    MessageResponse,
)

from app.services.vendor_service import VendorService


router = APIRouter(
    prefix="/vendors",
    tags=["Vendors"],
)


# ------------------------------------------------------------------
# Create Vendor Profile
# ------------------------------------------------------------------

@router.post(
    "/",
    response_model=VendorResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_vendor(
    vendor: VendorCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Create vendor profile.
    User must have VENDOR role.
    """

    vendor_required(current_user)

    created = VendorService.create_vendor(
        db=db,
        user_id=current_user.id,
        vendor=vendor,
    )

    if not created:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Vendor profile already exists.",
        )

    return created


# ------------------------------------------------------------------
# Vendor Dashboard
# ------------------------------------------------------------------

@router.get(
    "/dashboard",
    response_model=VendorDashboardResponse,
)
def vendor_dashboard(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Vendor dashboard statistics.
    """

    vendor_required(current_user)

    return VendorService.dashboard(
        db=db,
        user_id=current_user.id,
    )


# ------------------------------------------------------------------
# My Vendor Profile
# ------------------------------------------------------------------

@router.get(
    "/me",
    response_model=VendorResponse,
)
def my_vendor_profile(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Logged-in vendor profile.
    """

    vendor_required(current_user)

    vendor = VendorService.get_my_vendor(
        db=db,
        user_id=current_user.id,
    )

    if not vendor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vendor profile not found.",
        )

    return vendor


# ------------------------------------------------------------------
# Update Vendor Profile
# ------------------------------------------------------------------

@router.put(
    "/me",
    response_model=VendorResponse,
)
def update_vendor(
    vendor: VendorUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Update vendor profile.
    """

    vendor_required(current_user)

    updated = VendorService.update_vendor(
        db=db,
        user_id=current_user.id,
        vendor=vendor,
    )

    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vendor profile not found.",
        )

    return updated


# ------------------------------------------------------------------
# Vendor Orders
# ------------------------------------------------------------------

@router.get("/orders")
def vendor_orders(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Orders belonging to the logged-in vendor.
    """

    vendor_required(current_user)

    return VendorService.get_vendor_orders(
        db=db,
        user_id=current_user.id,
    )


# ------------------------------------------------------------------
# Vendor Products
# ------------------------------------------------------------------

@router.get("/products")
def vendor_products(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Products belonging to the logged-in vendor.
    """

    vendor_required(current_user)

    return VendorService.get_vendor_products(
        db=db,
        user_id=current_user.id,
    )


# ------------------------------------------------------------------
# Public Vendor List
# ------------------------------------------------------------------

@router.get(
    "/",
    response_model=list[VendorResponse],
)
def get_vendors(
    db: Session = Depends(get_db),
):
    """
    Public vendor list.
    """

    return VendorService.get_all_vendors(db)


# ------------------------------------------------------------------
# Vendor Details
# ------------------------------------------------------------------

@router.get(
    "/{vendor_id}",
    response_model=VendorResponse,
)
def get_vendor(
    vendor_id: int,
    db: Session = Depends(get_db),
):
    """
    Get vendor details.
    """

    vendor = VendorService.get_vendor_by_id(
        db=db,
        vendor_id=vendor_id,
    )

    if not vendor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vendor not found.",
        )

    return vendor


# ------------------------------------------------------------------
# Approve Vendor (Admin)
# ------------------------------------------------------------------

@router.put(
    "/{vendor_id}/approve",
    response_model=MessageResponse,
)
def approve_vendor(
    vendor_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Admin approves vendor.
    """

    admin_required(current_user)

    approved = VendorService.approve_vendor(
        db=db,
        vendor_id=vendor_id,
    )

    if not approved:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vendor not found.",
        )

    return MessageResponse(
        message="Vendor approved successfully."
    )


# ------------------------------------------------------------------
# Reject Vendor (Admin)
# ------------------------------------------------------------------

@router.put(
    "/{vendor_id}/reject",
    response_model=MessageResponse,
)
def reject_vendor(
    vendor_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Admin rejects vendor.
    """

    admin_required(current_user)

    rejected = VendorService.reject_vendor(
        db=db,
        vendor_id=vendor_id,
    )

    if not rejected:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vendor not found.",
        )

    return MessageResponse(
        message="Vendor rejected successfully."
    )