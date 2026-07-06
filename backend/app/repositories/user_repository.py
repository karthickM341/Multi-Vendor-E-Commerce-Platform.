from typing import Optional

from sqlalchemy.orm import Session

from app.models.user import User


class UserRepository:
    """
    Repository for User database operations.
    """

    # ==========================================================
    # Create
    # ==========================================================

    @staticmethod
    def create_user(
        db: Session,
        user: User,
    ) -> User:
        """
        Save a new user.
        """

        db.add(user)
        db.flush()
        db.refresh(user)

        return user

    # ==========================================================
    # Read
    # ==========================================================

    @staticmethod
    def get_by_id(
        db: Session,
        user_id: int,
    ) -> Optional[User]:
        """
        Get user by ID.
        """

        return (
            db.query(User)
            .filter(User.id == user_id)
            .first()
        )

    @staticmethod
    def get_by_email(
        db: Session,
        email: str,
    ) -> Optional[User]:
        """
        Get user by email.
        """

        return (
            db.query(User)
            .filter(User.email == email)
            .first()
        )

    @staticmethod
    def get_all_users(
        db: Session,
        skip: int = 0,
        limit: int = 100,
    ) -> list[User]:
        """
        Get all users.
        """

        return (
            db.query(User)
            .offset(skip)
            .limit(limit)
            .all()
        )

    @staticmethod
    def get_by_role(
        db: Session,
        role: str,
    ) -> list[User]:
        """
        Get users by role.
        """

        return (
            db.query(User)
            .filter(User.role == role)
            .all()
        )

    # ==========================================================
    # Update
    # ==========================================================

    @staticmethod
    def update_user(
        db: Session,
        user: User,
    ) -> User:
        """
        Update user.
        """

        db.flush()
        db.refresh(user)

        return user

    @staticmethod
    def activate_user(
        db: Session,
        user: User,
    ) -> User:
        """
        Activate user account.
        """

        user.is_active = True

        db.flush()
        db.refresh(user)

        return user

    @staticmethod
    def deactivate_user(
        db: Session,
        user: User,
    ) -> User:
        """
        Deactivate user account.
        """

        user.is_active = False

        db.flush()
        db.refresh(user)

        return user

    # ==========================================================
    # Delete
    # ==========================================================

    @staticmethod
    def delete_user(
        db: Session,
        user: User,
    ) -> None:
        """
        Delete user.
        """

        db.delete(user)
        db.flush()

    # ==========================================================
    # Statistics
    # ==========================================================

    @staticmethod
    def count_users(
        db: Session,
    ) -> int:
        """
        Total number of users.
        """

        return db.query(User).count()

    @staticmethod
    def count_active_users(
        db: Session,
    ) -> int:
        """
        Count active users.
        """

        return (
            db.query(User)
            .filter(User.is_active.is_(True))
            .count()
        )

    @staticmethod
    def count_inactive_users(
        db: Session,
    ) -> int:
        """
        Count inactive users.
        """

        return (
            db.query(User)
            .filter(User.is_active.is_(False))
            .count()
        )