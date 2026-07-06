from collections import defaultdict

from sqlalchemy.orm import Session

from app.models.order import Order, OrderItem, OrderStatus
from app.repositories.cart_repository import CartRepository
from app.repositories.order_repository import OrderRepository
from app.repositories.product_repository import ProductRepository


class OrderService:

    # ======================================================
    # Checkout
    # ======================================================

    @staticmethod
    def place_order(
        db: Session,
        current_user,
        shipping_address: str,
    ):

        cart = CartRepository.get_cart_by_customer(
            db,
            current_user.id,
        )

        if not cart:
            raise ValueError("Cart is empty.")

        cart_items = CartRepository.get_cart_items(
            db,
            cart.id,
        )

        if not cart_items:
            raise ValueError("Cart is empty.")

        # -----------------------------
        # Stock Validation
        # -----------------------------

        for item in cart_items:

            if item.product.stock < item.quantity:
                raise ValueError(
                    f"{item.product.name} is out of stock."
                )

        # -----------------------------
        # Split By Vendor
        # -----------------------------

        vendor_products = defaultdict(list)

        for item in cart_items:
            vendor_products[
                item.product.vendor_id
            ].append(item)

        created_orders = []

        # -----------------------------
        # Create Orders
        # -----------------------------

        for vendor_id, items in vendor_products.items():

            total = sum(
                item.quantity * item.product.price
                for item in items
            )

            order = Order(
                customer_id=current_user.id,
                vendor_id=vendor_id,
                total_amount=total,
                shipping_address=shipping_address,
            )

            OrderRepository.create_order(
                db,
                order,
            )

            for item in items:

                order_item = OrderItem(
                    order_id=order.id,
                    product_id=item.product.id,
                    quantity=item.quantity,
                    unit_price=item.product.price,
                    subtotal=item.quantity
                    * item.product.price,
                )

                OrderRepository.create_order_item(
                    db,
                    order_item,
                )

                # Reduce Stock

                item.product.stock -= item.quantity

                ProductRepository.update_product(
                    db,
                    item.product,
                )

            created_orders.append(order.id)

        # -----------------------------
        # Clear Cart
        # -----------------------------

        CartRepository.clear_cart(
            db,
            cart.id,
        )

        db.commit()

        return {
            "message": "Order placed successfully.",
            "order_ids": created_orders,
        }

    # ======================================================
    # Customer Orders
    # ======================================================

    @staticmethod
    def customer_orders(
        db: Session,
        current_user,
    ):

        return OrderRepository.get_customer_orders(
            db,
            current_user.id,
        )

    # ======================================================
    # Vendor Orders
    # ======================================================

    @staticmethod
    def vendor_orders(
        db: Session,
        vendor_id: int,
    ):

        return OrderRepository.get_vendor_orders(
            db,
            vendor_id,
        )

    # ======================================================
    # Get Order
    # ======================================================

    @staticmethod
    def get_order(
        db: Session,
        order_id: int,
    ):

        order = OrderRepository.get_order_by_id(
            db,
            order_id,
        )

        if not order:
            raise ValueError("Order not found.")

        return order

    # ======================================================
    # Update Status
    # ======================================================

    @staticmethod
    def update_status(
        db: Session,
        order_id: int,
        status: OrderStatus,
    ):

        order = OrderService.get_order(
            db,
            order_id,
        )

        order.status = status

        db.commit()
        db.refresh(order)

        return order

    # ======================================================
    # Cancel Order
    # ======================================================

    @staticmethod
    def cancel_order(
        db: Session,
        order_id: int,
    ):

        order = OrderService.get_order(
            db,
            order_id,
        )

        if order.status == OrderStatus.DELIVERED:
            raise ValueError(
                "Delivered orders cannot be cancelled."
            )

        order.status = OrderStatus.CANCELLED

        # Restore Stock

        for item in order.items:
            item.product.stock += item.quantity

        db.commit()

        return {
            "message": "Order cancelled successfully."
        }