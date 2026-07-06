from sqlalchemy.orm import Session

from app.models.product import Product
from app.repositories.product_repository import ProductRepository
from app.repositories.vendor_repository import VendorRepository


class ProductService:
    """
    Business logic for Product Management.
    """

    # ==========================================================
    # Create Product
    # ==========================================================

    @staticmethod
    def create_product(
        db: Session,
        current_user,
        product_data,
    ):
        """
        Create a new product.
        """

        vendor = VendorRepository.get_by_user_id(
            db,
            current_user.id,
        )

        if not vendor:
            raise ValueError("Vendor profile not found.")

        product = Product(
            vendor_id=vendor.id,
            category_id=product_data.category_id,
            name=product_data.name,
            description=product_data.description,
            price=product_data.price,
            stock=product_data.stock,
            image_url=product_data.image_url,
            sku=product_data.sku,
        )

        ProductRepository.create_product(db, product)
        db.commit()
        db.refresh(product)

        return product

    # ==========================================================
    # Get All Products
    # ==========================================================

    @staticmethod
    def get_all_products(
        db: Session,
        skip: int = 0,
        limit: int = 20,
    ):
        """
        Return all active products.
        """

        return ProductRepository.get_all_products(
            db,
            skip,
            limit,
        )

    # ==========================================================
    # Get Product By ID
    # ==========================================================

    @staticmethod
    def get_product(
        db: Session,
        product_id: int,
    ):
        """
        Return product by ID.
        """

        product = ProductRepository.get_by_id(
            db,
            product_id,
        )

        if not product:
            raise ValueError("Product not found.")

        return product

    # ==========================================================
    # Vendor Products
    # ==========================================================

    @staticmethod
    def vendor_products(
        db: Session,
        current_user,
    ):
        """
        Return logged-in vendor products.
        """

        vendor = VendorRepository.get_by_user_id(
            db,
            current_user.id,
        )

        if not vendor:
            raise ValueError("Vendor not found.")

        return ProductRepository.get_vendor_products(
            db,
            vendor.id,
        )

    # ==========================================================
    # Update Product
    # ==========================================================

    @staticmethod
    def update_product(
        db: Session,
        product_id: int,
        product_data,
    ):
        """
        Update product.
        """

        product = ProductRepository.get_by_id(
            db,
            product_id,
        )

        if not product:
            raise ValueError("Product not found.")

        update_data = product_data.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():
            setattr(product, field, value)

        ProductRepository.update_product(db, product)

        db.commit()
        db.refresh(product)

        return product

    # ==========================================================
    # Delete Product
    # ==========================================================

    @staticmethod
    def delete_product(
        db: Session,
        product_id: int,
    ):
        """
        Delete product.
        """

        product = ProductRepository.get_by_id(
            db,
            product_id,
        )

        if not product:
            raise ValueError("Product not found.")

        ProductRepository.delete_product(
            db,
            product,
        )

        db.commit()

        return {
            "message": "Product deleted successfully."
        }

    # ==========================================================
    # Search Products
    # ==========================================================

    @staticmethod
    def search_products(
        db: Session,
        keyword: str,
    ):
        """
        Search products.
        """

        return ProductRepository.search_products(
            db,
            keyword,
        )

    # ==========================================================
    # Products By Category
    # ==========================================================

    @staticmethod
    def products_by_category(
        db: Session,
        category_id: int,
    ):
        """
        Return products by category.
        """

        return ProductRepository.get_by_category(
            db,
            category_id,
        )

    # ==========================================================
    # Update Stock
    # ==========================================================

    @staticmethod
    def update_stock(
        db: Session,
        product_id: int,
        stock: int,
    ):
        """
        Update product stock.
        """

        product = ProductRepository.get_by_id(
            db,
            product_id,
        )

        if not product:
            raise ValueError("Product not found.")

        product.stock = stock

        ProductRepository.update_product(
            db,
            product,
        )

        db.commit()
        db.refresh(product)

        return product

    # ==========================================================
    # Low Stock Products
    # ==========================================================

    @staticmethod
    def low_stock_products(
        db: Session,
        threshold: int = 5,
    ):
        """
        Return low stock products.
        """

        return ProductRepository.low_stock_products(
            db,
            threshold,
        )