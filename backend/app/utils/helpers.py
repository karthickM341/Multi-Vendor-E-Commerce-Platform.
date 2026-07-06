from decimal import Decimal
from uuid import uuid4


def generate_sku(prefix: str = "PRD") -> str:
    """
    Generate a unique product SKU.
    Example: PRD-8F3A1B2C
    """
    return f"{prefix}-{uuid4().hex[:8].upper()}"


def generate_transaction_id() -> str:
    """
    Generate payment transaction ID.
    Example: TXN-A1B2C3D4
    """
    return f"TXN-{uuid4().hex[:8].upper()}"


def calculate_subtotal(price: Decimal, quantity: int) -> Decimal:
    """
    Calculate item subtotal.
    """
    return price * quantity


def calculate_total(items) -> Decimal:
    """
    Calculate total amount of items.

    items = [
        {"price": 100, "quantity": 2},
        {"price": 50, "quantity": 1},
    ]
    """

    total = Decimal("0")

    for item in items:
        total += Decimal(item["price"]) * item["quantity"]

    return total


def is_stock_available(stock: int, quantity: int) -> bool:
    """
    Check stock availability.
    """
    return stock >= quantity


def calculate_average_rating(reviews) -> float:
    """
    Calculate average product rating.
    """

    if not reviews:
        return 0.0

    total = sum(review.rating for review in reviews)

    return round(total / len(reviews), 2)