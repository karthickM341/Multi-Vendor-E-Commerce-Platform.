from sqlalchemy.orm import Session

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
)
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.auth import LoginRequest, UserRegister


class AuthService:
    """
    Authentication Business Logic
    """

    @staticmethod
    def register(
        db: Session,
        request: UserRegister,
    ):
        """
        Register new user.
        """

        existing_user = UserRepository.get_by_email(
            db,
            request.email,
        )

        if existing_user:
            raise ValueError("Email already registered.")

        print("Password value:", request.password)
        print("Password type:", type(request.password))
        print("Password length:", len(request.password))

        user = User(
            full_name=request.full_name,
            email=request.email,
            phone=request.phone,
            password=hash_password(request.password),
            role=request.role,
            is_active=True,
        )

        UserRepository.create_user(
            db,
            user,
        )

        db.commit()
        db.refresh(user)

        return user

    @staticmethod
    def login(
        db: Session,
        request: LoginRequest,
    ):
        """
        Login user.
        """

        user = UserRepository.get_by_email(
            db,
            request.email,
        )

        if not user:
            raise ValueError("Invalid email or password.")

        if not verify_password(
            request.password,
            user.password,
        ):
            raise ValueError("Invalid email or password.")

        if not user.is_active:
            raise ValueError("User account is inactive.")

        token = create_access_token(
            subject=user.id,
            email=user.email,
            role=user.role.value,
        )

        return {
    "message": "Login successful",
    "access_token": token,
    "token_type": "bearer",
    "user": {
        "id": user.id,
        "full_name": user.full_name,
        "email": user.email,
        "phone": user.phone,
        "role": user.role,
        "is_active": user.is_active,
    },
}

    @staticmethod
    def get_profile(
        current_user: User,
    ):
        """
        Return logged in user.
        """

        return current_user

    @staticmethod
    def change_password(
        db: Session,
        current_user: User,
        old_password: str,
        new_password: str,
    ):
        """
        Change user password.
        """

        if not verify_password(
            old_password,
            current_user.password,
        ):
            raise ValueError(
                "Old password is incorrect."
            )

        current_user.password = hash_password(
            new_password
        )

        db.commit()
        db.refresh(current_user)

        return {
            "message": "Password updated successfully."
        }

    @staticmethod
    def deactivate_account(
        db: Session,
        current_user: User,
    ):
        """
        Deactivate own account.
        """

        current_user.is_active = False

        db.commit()

        return {
            "message": "Account deactivated successfully."
        }