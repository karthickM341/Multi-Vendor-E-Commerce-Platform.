from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, EmailStr, Field


# ==========================================================
# User Role
# ==========================================================

class UserRole(str, Enum):
    ADMIN = "ADMIN"
    VENDOR = "VENDOR"
    CUSTOMER = "CUSTOMER"


# ==========================================================
# User Response
# ==========================================================

class UserResponse(BaseModel):
    id: int

    full_name: str

    email: EmailStr

    phone: str | None = None

    role: UserRole

    is_active: bool

    created_at: datetime

    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )


# ==========================================================
# Update Profile
# ==========================================================

class UserUpdate(BaseModel):
    full_name: str | None = Field(
        default=None,
        min_length=3,
        max_length=100,
    )

    phone: str | None = Field(
        default=None,
        max_length=20,
    )


# ==========================================================
# Change Password
# ==========================================================

class ChangePassword(BaseModel):
    old_password: str

    new_password: str = Field(
        ...,
        min_length=8,
        max_length=100,
    )


# ==========================================================
# User List
# ==========================================================

class UserListResponse(BaseModel):
    total_users: int

    users: list[UserResponse]


# ==========================================================
# Admin Update User
# ==========================================================

class AdminUserUpdate(BaseModel):
    full_name: str | None = None

    phone: str | None = None

    role: UserRole | None = None

    is_active: bool | None = None


# ==========================================================
# Generic Message
# ==========================================================

class MessageResponse(BaseModel):
    message: str