from sqlalchemy.orm import Session

from app.models.cart import Cart
from app.models.user import User
from app.repositories.cart_repository import CartRepository
from app.repositories.product_repository import ProductRepository


class CartService:
    """
    Business logic for shopping cart.
    """

    @staticmethod
    def get_cart(
        db: Session,
        current_user: User,
    ):
        """
        Get customer cart.
        """

        cart = CartRepository.get_cart_by_customer(
            db,
            current_user.id,
        )

        if not cart:
            cart = Cart(
                customer_id=current_user.id
            )
            cart = CartRepository.create_cart(
                db,
                current_user.id,
            )

        return cart

    # ======================================================
    # Add Product
    # ======================================================

    @staticmethod
    def add_to_cart(
        db: Session,
        current_user: User,
        product_id: int,
        quantity: int,
    ):
        """
        Add product into cart.
        """

        product = ProductRepository.get_by_id(
            db,
            product_id,
        )

        if not product:
            raise ValueError("Product not found.")

        if not product.is_active:
            raise ValueError("Product is unavailable.")

        if product.stock < quantity:
            raise ValueError("Insufficient stock.")

        cart = CartService.get_cart(
            db,
            current_user,
        )

        item = CartRepository.get_cart_item(
            db,
            cart.id,
            product_id,
        )

        if item:
            item.quantity += quantity
            CartRepository.update_quantity(
                db,
                item,
                item.quantity,
            )
        else:
            CartRepository.add_item(
                db,
                cart.id,
                product_id,
                quantity,
            )

        db.commit()

        return {
            "message": "Product added to cart."
        }

    # ======================================================
    # View Cart
    # ======================================================

    @staticmethod
    def view_cart(
        db: Session,
        current_user: User,
    ):

        cart = CartService.get_cart(
            db,
            current_user,
        )

        items = CartRepository.get_cart_items(
            db,
            cart.id,
        )

        total = 0

        for item in items:
            total += (
                item.quantity *
                item.product.price
            )

        return {
            "cart": cart,
            "items": items,
            "total_amount": total,
        }

    # ======================================================
    # Update Quantity
    # ======================================================

    @staticmethod
    def update_quantity(
        db: Session,
        current_user: User,
        product_id: int,
        quantity: int,
    ):

        cart = CartService.get_cart(
            db,
            current_user,
        )

        item = CartRepository.get_cart_item(
            db,
            cart.id,
            product_id,
        )

        if not item:
            raise ValueError("Item not found.")

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        if item.product.stock < quantity:
            raise ValueError("Insufficient stock.")

        CartRepository.update_quantity(
            db,
            item,
            quantity,
        )

        db.commit()

        return {
            "message": "Cart updated successfully."
        }

    # ======================================================
    # Remove Product
    # ======================================================

    @staticmethod
    def remove_item(
        db: Session,
        current_user: User,
        product_id: int,
    ):

        cart = CartService.get_cart(
            db,
            current_user,
        )

        item = CartRepository.get_cart_item(
            db,
            cart.id,
            product_id,
        )

        if not item:
            raise ValueError("Item not found.")

        CartRepository.delete_item(
            db,
            item,
        )

        db.commit()

        return {
            "message": "Item removed from cart."
        }

    # ======================================================
    # Clear Cart
    # ======================================================

    @staticmethod
    def clear_cart(
        db: Session,
        current_user: User,
    ):

        cart = CartService.get_cart(
            db,
            current_user,
        )

        CartRepository.clear_cart(
            db,
            cart.id,
        )

        db.commit()

        return {
            "message": "Cart cleared successfully."
        }

    # ======================================================
    # Cart Count
    # ======================================================

    @staticmethod
    def cart_count(
        db: Session,
        current_user: User,
    ):

        cart = CartService.get_cart(
            db,
            current_user,
        )

        count = CartRepository.get_cart_count(
            db,
            cart.id,
        )

        return {
            "cart_items": count
        }