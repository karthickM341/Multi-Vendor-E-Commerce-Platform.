from sqlalchemy.orm import Session

from app.models.cart import Cart, CartItem


class CartRepository:
    """
    Repository for Cart and CartItem database operations.
    """

    # ==========================================================
    # Cart
    # ==========================================================

    @staticmethod
    def get_cart_by_customer(
        db: Session,
        customer_id: int,
    ) -> Cart | None:
        """
        Get customer's cart.
        """

        return (
            db.query(Cart)
            .filter(Cart.customer_id == customer_id)
            .first()
        )

    @staticmethod
    def create_cart(
        db: Session,
        customer_id: int,
    ) -> Cart:
        """
        Create new cart.
        """

        cart = Cart(
            customer_id=customer_id,
        )

        db.add(cart)
        db.commit()
        db.refresh(cart)

        return cart

    # ==========================================================
    # Cart Items
    # ==========================================================

    @staticmethod
    def get_cart_item(
        db: Session,
        cart_id: int,
        product_id: int,
    ) -> CartItem | None:
        """
        Get a product from cart.
        """

        return (
            db.query(CartItem)
            .filter(
                CartItem.cart_id == cart_id,
                CartItem.product_id == product_id,
            )
            .first()
        )

    @staticmethod
    def get_cart_items(
        db: Session,
        cart_id: int,
    ) -> list[CartItem]:
        """
        Get all items from cart.
        """

        return (
            db.query(CartItem)
            .filter(CartItem.cart_id == cart_id)
            .all()
        )

    @staticmethod
    def add_item(
        db: Session,
        cart_id: int,
        product_id: int,
        quantity: int,
    ) -> CartItem:
        """
        Add product to cart.
        """

        item = CartItem(
            cart_id=cart_id,
            product_id=product_id,
            quantity=quantity,
        )

        db.add(item)
        db.commit()
        db.refresh(item)

        return item

    @staticmethod
    def update_quantity(
        db: Session,
        item: CartItem,
        quantity: int,
    ) -> CartItem:
        """
        Update product quantity.
        """

        item.quantity = quantity

        db.commit()
        db.refresh(item)

        return item

    @staticmethod
    def delete_item(
        db: Session,
        item: CartItem,
    ) -> None:
        """
        Remove product from cart.
        """

        db.delete(item)
        db.commit()

    @staticmethod
    def clear_cart(
        db: Session,
        cart_id: int,
    ) -> None:
        """
        Remove all products from cart.
        """

        (
            db.query(CartItem)
            .filter(CartItem.cart_id == cart_id)
            .delete()
        )

        db.commit()

    # ==========================================================
    # Count
    # ==========================================================

    @staticmethod
    def get_cart_count(
        db: Session,
        cart_id: int,
    ) -> int:
        """
        Number of products in cart.
        """

        return (
            db.query(CartItem)
            .filter(CartItem.cart_id == cart_id)
            .count()
        )