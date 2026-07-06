from sqlalchemy.orm import Session

from app.models.vendor import Vendor, VendorStatus
from app.repositories.vendor_repository import VendorRepository
from app.repositories.product_repository import ProductRepository
from app.repositories.order_repository import OrderRepository


class VendorService:
    """
    Business logic for Vendor Management.
    """

    # ==========================================================
    # Register Vendor
    # ==========================================================

    @staticmethod
    def register_vendor(
        db: Session,
        current_user,
        vendor_data,
    ):
        """
        Create vendor profile.
        """

        existing = VendorRepository.get_by_user_id(
            db,
            current_user.id,
        )

        if existing:
            raise ValueError(
                "Vendor profile already exists."
            )

        vendor = Vendor(
            user_id=current_user.id,
            shop_name=vendor_data.shop_name,
            shop_description=vendor_data.shop_description,
            shop_logo=vendor_data.shop_logo,
            phone=vendor_data.phone,
            address=vendor_data.address,
        )

        VendorRepository.create_vendor(
            db,
            vendor,
        )

        db.commit()
        db.refresh(vendor)

        return vendor

    # ==========================================================
    # Vendor Profile
    # ==========================================================

    @staticmethod
    def get_profile(
        db: Session,
        current_user,
    ):
        """
        Return logged-in vendor profile.
        """

        vendor = VendorRepository.get_by_user_id(
            db,
            current_user.id,
        )

        if not vendor:
            raise ValueError(
                "Vendor profile not found."
            )

        return vendor

    # ==========================================================
    # Update Vendor
    # ==========================================================

    @staticmethod
    def update_vendor(
        db: Session,
        current_user,
        vendor_data,
    ):
        """
        Update vendor profile.
        """

        vendor = VendorService.get_profile(
            db,
            current_user,
        )

        update_data = vendor_data.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(vendor, key, value)

        VendorRepository.update_vendor(
            db,
            vendor,
        )

        db.commit()
        db.refresh(vendor)

        return vendor

    # ==========================================================
    # Dashboard
    # ==========================================================

    @staticmethod
    def dashboard(
        db: Session,
        current_user,
    ):
        """
        Vendor dashboard statistics.
        """

        vendor = VendorService.get_profile(
            db,
            current_user,
        )

        products = ProductRepository.count_vendor_products(
            db,
            vendor.id,
        )

        orders = OrderRepository.count_vendor_orders(
            db,
            vendor.id,
        )

        return {
            "vendor": vendor.shop_name,
            "total_products": products,
            "total_orders": orders,
            "status": vendor.status.value,
        }

    # ==========================================================
    # Vendor Products
    # ==========================================================

    @staticmethod
    def products(
        db: Session,
        current_user,
    ):
        """
        Return vendor products.
        """

        vendor = VendorService.get_profile(
            db,
            current_user,
        )

        return ProductRepository.get_vendor_products(
            db,
            vendor.id,
        )

    # ==========================================================
    # Vendor Orders
    # ==========================================================

    @staticmethod
    def orders(
        db: Session,
        current_user,
    ):
        """
        Return vendor orders.
        """

        vendor = VendorService.get_profile(
            db,
            current_user,
        )

        return OrderRepository.get_vendor_orders(
            db,
            vendor.id,
        )

    # ==========================================================
    # Activate Vendor
    # ==========================================================

    @staticmethod
    def activate(
        db: Session,
        vendor_id: int,
    ):
        """
        Activate vendor.
        """

        vendor = VendorRepository.get_by_id(
            db,
            vendor_id,
        )

        if not vendor:
            raise ValueError(
                "Vendor not found."
            )

        vendor.is_active = True

        db.commit()
        db.refresh(vendor)

        return vendor

    # ==========================================================
    # Deactivate Vendor
    # ==========================================================

    @staticmethod
    def deactivate(
        db: Session,
        vendor_id: int,
    ):
        """
        Deactivate vendor.
        """

        vendor = VendorRepository.get_by_id(
            db,
            vendor_id,
        )

        if not vendor:
            raise ValueError(
                "Vendor not found."
            )

        vendor.is_active = False

        db.commit()
        db.refresh(vendor)

        return vendor

    # ==========================================================
    # Approve Vendor
    # ==========================================================

    @staticmethod
    def approve(
        db: Session,
        vendor_id: int,
    ):
        """
        Approve vendor.
        """

        vendor = VendorRepository.get_by_id(
            db,
            vendor_id,
        )

        if not vendor:
            raise ValueError(
                "Vendor not found."
            )

        vendor.status = VendorStatus.APPROVED

        db.commit()
        db.refresh(vendor)

        return vendor