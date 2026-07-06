from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user

from app.schemas.auth import (
    UserRegister,
    LoginRequest,
    LoginResponse,
    AuthUserResponse,
)
from fastapi.security import OAuth2PasswordRequestForm
from app.services.auth_service import AuthService


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


# ---------------------------------------------------------
# Register
# ---------------------------------------------------------

@router.post(
    "/register",
    response_model=AuthUserResponse,
    status_code=status.HTTP_201_CREATED
)
def register(
    user_data: UserRegister,
    db: Session = Depends(get_db),
):
    """
    Register a new user.

    Roles:
    - ADMIN
    - VENDOR
    - CUSTOMER
    """

    user = AuthService.register (db, user_data)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already exists."
        )

    return user


# ---------------------------------------------------------
# Login
# ---------------------------------------------------------

@router.post(
    "/login",
    response_model=LoginResponse,
)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    """
    Authenticate user and return JWT token.
    """
    request = LoginRequest(
        email=form_data.username,
        password=form_data.password,
    )


    token = AuthService.login (
        db=db,
        request=request,
    )

    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
        )

    return token


# ---------------------------------------------------------
# Current User
# ---------------------------------------------------------

@router.get(
    "/me",
    response_model=AuthUserResponse
)
def get_profile(
    current_user=Depends(get_current_user),
):
    """
    Get currently logged-in user's profile.
    """
    return current_user


# ---------------------------------------------------------
# Refresh Token (Optional)
# ---------------------------------------------------------

@router.post("/refresh")
def refresh_token(
    current_user=Depends(get_current_user),
):
    """
    Generate a new access token.
    """

    token = AuthService.refresh_access_token(current_user)

    return {
        "access_token": token,
        "token_type": "bearer"
    }


# ---------------------------------------------------------
# Verify Token
# ---------------------------------------------------------

@router.get("/verify")
def verify_token(
    current_user=Depends(get_current_user),
):
    """
    Verify JWT token validity.
    """

    return {
        "valid": True,
        "user_id": current_user.id,
        "email": current_user.email,
        "role": current_user.role,
    }