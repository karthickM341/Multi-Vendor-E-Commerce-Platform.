from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, EmailStr, Field


# ==========================================================
# User Roles
# ==========================================================

class UserRole(str, Enum):
    ADMIN = "ADMIN"
    VENDOR = "VENDOR"
    CUSTOMER = "CUSTOMER"


# ==========================================================
# User Registration
# ==========================================================

class UserRegister(BaseModel):
    full_name: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    phone: str | None = Field(default=None, max_length=20)
    password: str = Field(..., min_length=8, max_length=100)
    role: UserRole = UserRole.CUSTOMER


# ==========================================================
# User Login
# ==========================================================

class LoginRequest(BaseModel):
    email: EmailStr
    password: str


# ==========================================================
# JWT Token Response
# ==========================================================

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ==========================================================
# JWT Payload
# ==========================================================

class TokenPayload(BaseModel):
    sub: str
    email: EmailStr
    role: UserRole
    exp: datetime


# ==========================================================
# Authenticated User
# ==========================================================

class AuthUserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    phone: str | None = None
    role: UserRole
    is_active: bool

    model_config = ConfigDict(from_attributes=True)


# ==========================================================
# Registration Response
# ==========================================================

class RegisterResponse(BaseModel):
    message: str
    user: AuthUserResponse


# ==========================================================
# Login Response
# ==========================================================

class LoginResponse(BaseModel):
    message: str
    access_token: str
    token_type: str = "bearer"
    user: AuthUserResponse


# ==========================================================
# Generic Message Response
# ==========================================================

class MessageResponse(BaseModel):
    message: str