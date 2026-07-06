from sqlalchemy.orm import Session

from app.core.security import hash_password, verify_password
from app.models.user import User
from app.schemas.user import UserUpdate, ChangePassword


class UserService:
    """
    User Service
    """

    @staticmethod
    def get_all_users(db: Session):
        return db.query(User).all()

    @staticmethod
    def get_user_by_id(db: Session, user_id: int):
        return db.query(User).filter(User.id == user_id).first()

    @staticmethod
    def update_profile(
        db: Session,
        user_id: int,
        user: UserUpdate,
    ):
        db_user = db.query(User).filter(User.id == user_id).first()

        if not db_user:
            return None

        if user.full_name is not None:
            db_user.full_name = user.full_name

        if user.phone is not None:
            db_user.phone = user.phone

        db.commit()
        db.refresh(db_user)

        return db_user

    @staticmethod
    def change_password(
        db: Session,
        user_id: int,
        password_data: ChangePassword,
    ):
        db_user = db.query(User).filter(User.id == user_id).first()

        if not db_user:
            return False

        if not verify_password(
            password_data.old_password,
            db_user.password,
        ):
            return False

        db_user.password = hash_password(
            password_data.new_password
        )

        db.commit()

        return True

    @staticmethod
    def delete_account(
        db: Session,
        user_id: int,
    ):
        db_user = db.query(User).filter(User.id == user_id).first()

        if not db_user:
            return False

        db.delete(db_user)
        db.commit()

        return True

    @staticmethod
    def activate_user(
        db: Session,
        user_id: int,
    ):
        db_user = db.query(User).filter(User.id == user_id).first()

        if not db_user:
            return False

        db_user.is_active = True

        db.commit()

        return True

    @staticmethod
    def deactivate_user(
        db: Session,
        user_id: int,
    ):
        db_user = db.query(User).filter(User.id == user_id).first()

        if not db_user:
            return False

        db_user.is_active = False

        db.commit()

        return True