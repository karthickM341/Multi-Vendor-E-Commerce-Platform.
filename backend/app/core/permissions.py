from fastapi import HTTPException, status

from app.models.user import User


# ==========================================================
# User Roles
# ==========================================================

ADMIN = "ADMIN"
VENDOR = "VENDOR"
CUSTOMER = "CUSTOMER"


# ==========================================================
# Admin Permission
# ==========================================================

def admin_required(current_user: User):
    """
    Allow only Admin users.
    """

    if current_user.role != ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required.",
        )

    return current_user


# ==========================================================
# Vendor Permission
# ==========================================================

def vendor_required(current_user: User):
    """
    Allow only Vendor users.
    """

    if current_user.role != VENDOR:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Vendor access required.",
        )

    return current_user


# ==========================================================
# Customer Permission
# ==========================================================

def customer_required(current_user: User):
    """
    Allow only Customer users.
    """

    if current_user.role != CUSTOMER:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Customer access required.",
        )

    return current_user


# ==========================================================
# Admin or Vendor
# ==========================================================

def admin_or_vendor(current_user: User):
    """
    Allow Admin or Vendor users.
    """

    if current_user.role not in [ADMIN, VENDOR]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin or Vendor access required.",
        )

    return current_user


# ==========================================================
# Admin or Customer
# ==========================================================

def admin_or_customer(current_user: User):
    """
    Allow Admin or Customer users.
    """

    if current_user.role not in [ADMIN, CUSTOMER]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin or Customer access required.",
        )

    return current_user


# ==========================================================
# Any Authenticated User
# ==========================================================

def authenticated_user(current_user: User):
    """
    Ensure user account is active.
    """

    if not current_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Inactive account.",
        )

    return current_user