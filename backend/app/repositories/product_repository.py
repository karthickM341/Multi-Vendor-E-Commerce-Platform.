from typing import Optional

from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.product import Product


class ProductRepository:
    """
    Repository for Product database operations.
    """

    # ==========================================================
    # Create
    # ==========================================================

    @staticmethod
    def create_product(
        db: Session,
        product: Product,
    ) -> Product:
        """
        Save a new product.
        """

        db.add(product)
        db.flush()
        db.refresh(product)

        return product

    # ==========================================================
    # Read
    # ==========================================================

    @staticmethod
    def get_by_id(
        db: Session,
        product_id: int,
    ) -> Optional[Product]:
        """
        Get product by ID.
        """

        return (
            db.query(Product)
            .filter(Product.id == product_id)
            .first()
        )

    @staticmethod
    def get_by_sku(
        db: Session,
        sku: str,
    ) -> Optional[Product]:
        """
        Get product by SKU.
        """

        return (
            db.query(Product)
            .filter(Product.sku == sku)
            .first()
        )

    @staticmethod
    def get_all_products(
        db: Session,
        skip: int = 0,
        limit: int = 10,
    ) -> list[Product]:
        """
        Get all active products.
        """

        return (
            db.query(Product)
            .filter(Product.is_active == True)
            .offset(skip)
            .limit(limit)
            .all()
        )

    @staticmethod
    def get_vendor_products(
        db: Session,
        vendor_id: int,
    ) -> list[Product]:
        """
        Get all products of a vendor.
        """

        return (
            db.query(Product)
            .filter(Product.vendor_id == vendor_id)
            .all()
        )

    @staticmethod
    def get_by_category(
        db: Session,
        category_id: int,
        skip: int = 0,
        limit: int = 10,
    ) -> list[Product]:
        """
        Get products by category.
        """

        return (
            db.query(Product)
            .filter(
                Product.category_id == category_id,
                Product.is_active == True,
            )
            .offset(skip)
            .limit(limit)
            .all()
        )

    @staticmethod
    def search_products(
        db: Session,
        keyword: str,
        skip: int = 0,
        limit: int = 10,
    ) -> list[Product]:
        """
        Search products by name or description.
        """

        return (
            db.query(Product)
            .filter(
                Product.is_active == True,
                or_(
                    Product.name.ilike(f"%{keyword}%"),
                    Product.description.ilike(f"%{keyword}%"),
                ),
            )
            .offset(skip)
            .limit(limit)
            .all()
        )

    # ==========================================================
    # Update
    # ==========================================================

    @staticmethod
    def update_product(
        db: Session,
        product: Product,
    ) -> Product:
        """
        Update product.
        """

        db.flush()
        db.refresh(product)

        return product

    @staticmethod
    def update_stock(
        db: Session,
        product: Product,
        quantity: int,
    ) -> Product:
        """
        Update product stock.
        """

        product.stock = quantity

        db.flush()
        db.refresh(product)

        return product

    # ==========================================================
    # Delete
    # ==========================================================

    @staticmethod
    def delete_product(
        db: Session,
        product: Product,
    ) -> None:
        """
        Delete product.
        """

        db.delete(product)
        db.flush()

    # ==========================================================
    # Statistics
    # ==========================================================

    @staticmethod
    def count_products(
        db: Session,
    ) -> int:
        """
        Count all products.
        """

        return db.query(Product).count()

    @staticmethod
    def count_vendor_products(
        db: Session,
        vendor_id: int,
    ) -> int:
        """
        Count vendor products.
        """

        return (
            db.query(Product)
            .filter(Product.vendor_id == vendor_id)
            .count()
        )

    @staticmethod
    def low_stock_products(
        db: Session,
        threshold: int = 5,
    ) -> list[Product]:
        """
        Get products with low stock.
        """

        return (
            db.query(Product)
            .filter(
                Product.stock <= threshold,
                Product.is_active == True,
            )
            .all()
        )