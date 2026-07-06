from typing import Optional

from sqlalchemy.orm import Session

from app.models.vendor import Vendor, VendorStatus


class VendorRepository:
    """
    Repository for Vendor database operations.
    """

    # ==========================================================
    # Create
    # ==========================================================

    @staticmethod
    def create_vendor(
        db: Session,
        vendor: Vendor,
    ) -> Vendor:
        """
        Save a new vendor.
        """

        db.add(vendor)
        db.flush()
        db.refresh(vendor)

        return vendor

    # ==========================================================
    # Read
    # ==========================================================

    @staticmethod
    def get_by_id(
        db: Session,
        vendor_id: int,
    ) -> Optional[Vendor]:
        """
        Get vendor by ID.
        """

        return (
            db.query(Vendor)
            .filter(Vendor.id == vendor_id)
            .first()
        )

    @staticmethod
    def get_by_user_id(
        db: Session,
        user_id: int,
    ) -> Optional[Vendor]:
        """
        Get vendor by user ID.
        """

        return (
            db.query(Vendor)
            .filter(Vendor.user_id == user_id)
            .first()
        )

    @staticmethod
    def get_by_shop_name(
        db: Session,
        shop_name: str,
    ) -> Optional[Vendor]:
        """
        Get vendor by shop name.
        """

        return (
            db.query(Vendor)
            .filter(Vendor.shop_name == shop_name)
            .first()
        )

    @staticmethod
    def get_all_vendors(
        db: Session,
        skip: int = 0,
        limit: int = 100,
    ) -> list[Vendor]:
        """
        Get all vendors.
        """

        return (
            db.query(Vendor)
            .offset(skip)
            .limit(limit)
            .all()
        )

    @staticmethod
    def get_approved_vendors(
        db: Session,
    ) -> list[Vendor]:
        """
        Get approved vendors.
        """

        return (
            db.query(Vendor)
            .filter(
                Vendor.status == VendorStatus.APPROVED
            )
            .all()
        )

    # ==========================================================
    # Update
    # ==========================================================

    @staticmethod
    def update_vendor(
        db: Session,
        vendor: Vendor,
    ) -> Vendor:
        """
        Update vendor.
        """

        db.flush()
        db.refresh(vendor)

        return vendor

    @staticmethod
    def approve_vendor(
        db: Session,
        vendor: Vendor,
    ) -> Vendor:
        """
        Approve vendor.
        """

        vendor.status = VendorStatus.APPROVED

        db.flush()
        db.refresh(vendor)

        return vendor

    @staticmethod
    def reject_vendor(
        db: Session,
        vendor: Vendor,
    ) -> Vendor:
        """
        Reject vendor.
        """

        vendor.status = VendorStatus.REJECTED

        db.flush()
        db.refresh(vendor)

        return vendor

    @staticmethod
    def activate_vendor(
        db: Session,
        vendor: Vendor,
    ) -> Vendor:
        """
        Activate vendor.
        """

        vendor.is_active = True

        db.flush()
        db.refresh(vendor)

        return vendor

    @staticmethod
    def deactivate_vendor(
        db: Session,
        vendor: Vendor,
    ) -> Vendor:
        """
        Deactivate vendor.
        """

        vendor.is_active = False

        db.flush()
        db.refresh(vendor)

        return vendor

    # ==========================================================
    # Delete
    # ==========================================================

    @staticmethod
    def delete_vendor(
        db: Session,
        vendor: Vendor,
    ) -> None:
        """
        Delete vendor.
        """

        db.delete(vendor)
        db.flush()

    # ==========================================================
    # Statistics
    # ==========================================================

    @staticmethod
    def count_vendors(
        db: Session,
    ) -> int:
        """
        Count all vendors.
        """

        return db.query(Vendor).count()

    @staticmethod
    def count_approved_vendors(
        db: Session,
    ) -> int:
        """
        Count approved vendors.
        """

        return (
            db.query(Vendor)
            .filter(
                Vendor.status == VendorStatus.APPROVED
            )
            .count()
        )

    @staticmethod
    def count_pending_vendors(
        db: Session,
    ) -> int:
        """
        Count pending vendors.
        """

        return (
            db.query(Vendor)
            .filter(
                Vendor.status == VendorStatus.PENDING
            )
            .count()
        )