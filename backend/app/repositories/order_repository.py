from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.models.order import Order, OrderItem


class OrderRepository:
    """
    Repository for Order and OrderItem database operations.
    """

    # ==========================================================
    # Orders
    # ==========================================================

    @staticmethod
    def create_order(
        db: Session,
        order: Order,
    ) -> Order:
        """
        Save a new order.
        """

        db.add(order)
        db.flush()
        db.refresh(order)

        return order

    @staticmethod
    def get_order_by_id(
        db: Session,
        order_id: int,
    ) -> Order | None:
        """
        Get order by ID.
        """

        return (
            db.query(Order)
            .filter(Order.id == order_id)
            .first()
        )

    @staticmethod
    def get_customer_orders(
        db: Session,
        customer_id: int,
    ) -> list[Order]:
        """
        Get all orders for a customer.
        """

        return (
            db.query(Order)
            .filter(Order.customer_id == customer_id)
            .order_by(desc(Order.created_at))
            .all()
        )

    @staticmethod
    def get_vendor_orders(
        db: Session,
        vendor_id: int,
    ) -> list[Order]:
        """
        Get all orders belonging to a vendor.
        """

        return (
            db.query(Order)
            .filter(Order.vendor_id == vendor_id)
            .order_by(desc(Order.created_at))
            .all()
        )

    @staticmethod
    def get_all_orders(
        db: Session,
    ) -> list[Order]:
        """
        Get every order.
        """

        return (
            db.query(Order)
            .order_by(desc(Order.created_at))
            .all()
        )

    @staticmethod
    def update_order(
        db: Session,
        order: Order,
    ) -> Order:
        """
        Update existing order.
        """

        db.flush()
        db.refresh(order)

        return order

    @staticmethod
    def delete_order(
        db: Session,
        order: Order,
    ):
        """
        Delete order.
        """

        db.delete(order)
        db.flush()

    # ==========================================================
    # Order Items
    # ==========================================================

    @staticmethod
    def create_order_item(
        db: Session,
        order_item: OrderItem,
    ) -> OrderItem:
        """
        Save order item.
        """

        db.add(order_item)
        db.flush()
        db.refresh(order_item)

        return order_item

    @staticmethod
    def get_order_items(
        db: Session,
        order_id: int,
    ) -> list[OrderItem]:
        """
        Get items of an order.
        """

        return (
            db.query(OrderItem)
            .filter(OrderItem.order_id == order_id)
            .all()
        )

    @staticmethod
    def delete_order_item(
        db: Session,
        order_item: OrderItem,
    ):
        """
        Delete order item.
        """

        db.delete(order_item)
        db.flush()

    # ==========================================================
    # Status
    # ==========================================================

    @staticmethod
    def update_order_status(
        db: Session,
        order: Order,
        status,
    ) -> Order:
        """
        Update order status.
        """

        order.status = status

        db.flush()
        db.refresh(order)

        return order

    @staticmethod
    def update_payment_status(
        db: Session,
        order: Order,
        payment_status,
    ) -> Order:
        """
        Update payment status.
        """

        order.payment_status = payment_status

        db.flush()
        db.refresh(order)

        return order

    # ==========================================================
    # Statistics
    # ==========================================================

    @staticmethod
    def count_customer_orders(
        db: Session,
        customer_id: int,
    ) -> int:
        """
        Count customer orders.
        """

        return (
            db.query(Order)
            .filter(Order.customer_id == customer_id)
            .count()
        )

    @staticmethod
    def count_vendor_orders(
        db: Session,
        vendor_id: int,
    ) -> int:
        """
        Count vendor orders.
        """

        return (
            db.query(Order)
            .filter(Order.vendor_id == vendor_id)
            .count()
        )