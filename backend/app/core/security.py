import re
from datetime import datetime, timedelta, timezone
from typing import Any, Optional

from jose import JWTError, jwt
from passlib.context import CryptContext

from app.core.config import settings


class SecurityManager:
    """
    Enterprise Security Utilities
    """

    pwd_context = CryptContext(
        schemes=["bcrypt"],
        deprecated="auto",
    )
    
    @classmethod
    def validate_password(cls, password: str) -> None:
      """
      Validate password strength.

      Rules:
      - Minimum 8 characters
      - At least one uppercase letter
      - At least one lowercase letter
      - At least one digit
      - At least one special character
      """

      pattern = (
        r"^(?=.*[a-z])"
        r"(?=.*[A-Z])"
        r"(?=.*\d)"
        r"(?=.*[@$!%*?&])"
        r"[A-Za-z\d@$!%*?&]{8,}$"
        )

      if not re.match(pattern,password):
        raise ValueError(
            "Password must contain at least 8 characters, "
            "one uppercase letter, one lowercase letter, "
            "one number, and one special character."
        )

    @classmethod
    def hash_password(cls, password: str) -> str:
       """
       Validate and hash password.
       """

       cls.validate_password(password)

       return cls.pwd_context.hash(password)

    @classmethod
    def verify_password(
        cls,
        plain_password: str,
        hashed_password: str,
    ) -> bool:
        """
        Verify password.
        """
        return cls.pwd_context.verify(
            plain_password,
            hashed_password,
        )

    @classmethod
    def create_access_token(
        cls,
        subject: Any,
        email: str,
        role: str,
        expires_delta: Optional[timedelta] = None,
    ) -> str:
        """
        Generate JWT Access Token.
        """

        if expires_delta:
            expire = datetime.now(timezone.utc) + expires_delta
        else:
            expire = datetime.now(timezone.utc) + timedelta(
                minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
            )

        payload = {
            "sub": str(subject),
            "email": email,
            "role": role,
            "exp": expire,
        }

        return jwt.encode(
            payload,
            settings.SECRET_KEY,
            algorithm=settings.ALGORITHM,
        )

    @classmethod
    def verify_access_token(cls, token: str) -> dict:
        """
        Decode and verify JWT token.
        """

        try:
            payload = jwt.decode(
                token,
                settings.SECRET_KEY,
                algorithms=[settings.ALGORITHM],
            )

            return payload

        except JWTError:
            raise JWTError("Invalid or expired token")

# Helper Functions
def validate_password(password: str) -> None:
    return SecurityManager.validate_password(password)


def hash_password(password: str) -> str:
    return SecurityManager.hash_password(password)


def verify_password(
    plain_password: str,
    hashed_password: str,
) -> bool:
    return SecurityManager.verify_password(
        plain_password,
        hashed_password,
    )


def create_access_token(
    subject: Any,
    email: str,
    role: str,
) -> str:
    return SecurityManager.create_access_token(
        subject=subject,
        email=email,
        role=role,
    )


def verify_access_token(token: str) -> dict:
    return SecurityManager.verify_access_token(token)