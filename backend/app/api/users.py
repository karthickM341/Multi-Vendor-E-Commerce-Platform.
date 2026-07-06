from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.core.permissions import admin_required

from app.schemas.user import (
    UserResponse,
    UserUpdate,
    ChangePassword,
    MessageResponse,
)

from app.services.user_service import UserService


router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


# ------------------------------------------------------------------
# Current User Profile
# ------------------------------------------------------------------

@router.get(
    "/me",
    response_model=UserResponse,
)
def get_my_profile(
    current_user=Depends(get_current_user),
):
    """
    Get logged-in user's profile.
    """
    return current_user


# ------------------------------------------------------------------
# Update Profile
# ------------------------------------------------------------------

@router.put(
    "/me",
    response_model=UserResponse,
)
def update_profile(
    user: UserUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Update logged-in user's profile.
    """

    updated_user = UserService.update_profile(
        db=db,
        user_id=current_user.id,
        user=user,
    )

    if not updated_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found."
        )

    return updated_user


# ------------------------------------------------------------------
# Change Password
# ------------------------------------------------------------------

@router.put(
    "/change-password",
    response_model=MessageResponse,
)
def change_password(
    password: ChangePassword,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Change current user's password.
    """

    changed = UserService.change_password(
        db=db,
        user_id=current_user.id,
        password_data=password,
    )

    if not changed:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unable to change password."
        )

    return MessageResponse(
        message="Password changed successfully."
    )


# ------------------------------------------------------------------
# Delete My Account
# ------------------------------------------------------------------

@router.delete(
    "/me",
    response_model=MessageResponse,
)
def delete_my_account(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Delete logged-in user's account.
    """

    deleted = UserService.delete_account(
        db=db,
        user_id=current_user.id,
    )

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found."
        )

    return MessageResponse(
        message="Account deleted successfully."
    )


# ------------------------------------------------------------------
# Get All Users (Admin)
# ------------------------------------------------------------------

@router.get(
    "/",
    response_model=list[UserResponse],
)
def get_all_users(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Admin can view all users.
    """

    admin_required(current_user)

    return UserService.get_all_users(db)


# ------------------------------------------------------------------
# Get User By ID (Admin)
# ------------------------------------------------------------------

@router.get(
    "/{user_id}",
    response_model=UserResponse,
)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Admin gets user details.
    """

    admin_required(current_user)

    user = UserService.get_user_by_id(
        db=db,
        user_id=user_id,
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found."
        )

    return user


# ------------------------------------------------------------------
# Activate User (Admin)
# ------------------------------------------------------------------

@router.put(
    "/{user_id}/activate",
    response_model=MessageResponse,
)
def activate_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Activate a user account.
    """

    admin_required(current_user)

    activated = UserService.activate_user(
        db=db,
        user_id=user_id,
    )

    if not activated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found."
        )

    return MessageResponse(
        message="User activated successfully."
    )


# ------------------------------------------------------------------
# Deactivate User (Admin)
# ------------------------------------------------------------------

@router.put(
    "/{user_id}/deactivate",
    response_model=MessageResponse,
)
def deactivate_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Deactivate a user account.
    """

    admin_required(current_user)

    deactivated = UserService.deactivate_user(
        db=db,
        user_id=user_id,
    )

    if not deactivated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found."
        )

    return MessageResponse(
        message="User deactivated successfully."
    )