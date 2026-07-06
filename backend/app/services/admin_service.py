from sqlalchemy.orm import Session

from app.models.user import User
from app.models.vendor import Vendor, VendorStatus
from app.models.product import Product
from app.models.order import Order
from app.models.payment import Payment


class AdminService:

    # ==========================================================
    # Dashboard
    # ==========================================================

    @staticmethod
    def dashboard(db: Session):
        return {
            "total_users": db.query(User).count(),
            "total_vendors": db.query(Vendor).count(),
            "total_products": db.query(Product).count(),
            "total_orders": db.query(Order).count(),
            "total_payments": db.query(Payment).count(),
        }

    # ==========================================================
    # Users
    # ==========================================================

    @staticmethod
    def get_all_users(db: Session):
        return db.query(User).all()

    @staticmethod
    def get_user(db: Session, user_id: int):
        return (
            db.query(User)
            .filter(User.id == user_id)
            .first()
        )

    @staticmethod
    def activate_user(db: Session, user_id: int):

        user = AdminService.get_user(db, user_id)

        if not user:
            return None

        user.is_active = True

        db.commit()
        db.refresh(user)

        return user

    @staticmethod
    def deactivate_user(db: Session, user_id: int):

        user = AdminService.get_user(db, user_id)

        if not user:
            return None

        user.is_active = False

        db.commit()
        db.refresh(user)

        return user

    # ==========================================================
    # Vendors
    # ==========================================================

    @staticmethod
    def get_all_vendors(db: Session):
        return db.query(Vendor).all()

    @staticmethod
    def approve_vendor(db: Session, vendor_id: int):

        vendor = (
            db.query(Vendor)
            .filter(Vendor.id == vendor_id)
            .first()
        )

        if not vendor:
            return None

        vendor.status = VendorStatus.APPROVED

        db.commit()
        db.refresh(vendor)

        return vendor

    @staticmethod
    def reject_vendor(db: Session, vendor_id: int):

        vendor = (
            db.query(Vendor)
            .filter(Vendor.id == vendor_id)
            .first()
        )

        if not vendor:
            return None

        vendor.status = VendorStatus.REJECTED

        db.commit()
        db.refresh(vendor)

        return vendor

    # ==========================================================
    # Products
    # ==========================================================

    @staticmethod
    def get_all_products(db: Session):
        return db.query(Product).all()

    @staticmethod
    def delete_product(db: Session, product_id: int):

        product = (
            db.query(Product)
            .filter(Product.id == product_id)
            .first()
        )

        if not product:
            return False

        db.delete(product)
        db.commit()

        return True

    # ==========================================================
    # Orders
    # ==========================================================

    @staticmethod
    def get_all_orders(db: Session):
        return db.query(Order).all()

    # ==========================================================
    # Payments
    # ==========================================================

    @staticmethod
    def get_all_payments(db: Session):
        return db.query(Payment).all()