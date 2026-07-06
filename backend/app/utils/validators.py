import re


def validate_password(password: str) -> bool:
    """
    Validate password strength.

    Rules:
    - Minimum 8 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one digit
    - At least one special character
    """

    pattern = (
        r"^(?=.*[a-z])"
        r"(?=.*[A-Z])"
        r"(?=.*\d)"
        r"(?=.*[@$!%*?&])"
        r"[A-Za-z\d@$!%*?&]{8,}$"
    )

    return bool(re.match(pattern, password))


def validate_phone(phone: str) -> bool:
    """
    Validate phone number.
    Accepts 10 to 15 digits.
    """

    pattern = r"^\d{10,15}$"

    return bool(re.match(pattern, phone))


def validate_price(price: float) -> bool:
    """
    Price must be greater than zero.
    """

    return price > 0


def validate_stock(stock: int) -> bool:
    """
    Stock cannot be negative.
    """

    return stock >= 0


def validate_rating(rating: int) -> bool:
    """
    Rating must be between 1 and 5.
    """

    return 1 <= rating <= 5


def validate_quantity(quantity: int) -> bool:
    """
    Quantity must be greater than zero.
    """

    return quantity > 0


def validate_name(name: str) -> bool:
    """
    Name must contain at least 2 characters.
    """

    return len(name.strip()) >= 2