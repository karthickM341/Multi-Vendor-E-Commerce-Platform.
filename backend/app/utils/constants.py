"""
Application Constants
"""

# ==========================================================
# User Roles
# ==========================================================

ADMIN = "ADMIN"
VENDOR = "VENDOR"
CUSTOMER = "CUSTOMER"


# ==========================================================
# Vendor Status
# ==========================================================

VENDOR_PENDING = "PENDING"
VENDOR_APPROVED = "APPROVED"
VENDOR_REJECTED = "REJECTED"


# ==========================================================
# Order Status
# ==========================================================

ORDER_PENDING = "PENDING"
ORDER_PAID = "PAID"
ORDER_SHIPPED = "SHIPPED"
ORDER_DELIVERED = "DELIVERED"
ORDER_CANCELLED = "CANCELLED"


# ==========================================================
# Payment Status
# ==========================================================

PAYMENT_PENDING = "PENDING"
PAYMENT_SUCCESS = "SUCCESS"
PAYMENT_FAILED = "FAILED"
PAYMENT_REFUNDED = "REFUNDED"


# ==========================================================
# Payment Methods
# ==========================================================

PAYMENT_CARD = "CARD"
PAYMENT_UPI = "UPI"
PAYMENT_NET_BANKING = "NET_BANKING"
PAYMENT_WALLET = "WALLET"
PAYMENT_CASH_ON_DELIVERY = "CASH_ON_DELIVERY"


# ==========================================================
# Pagination
# ==========================================================

DEFAULT_PAGE = 1
DEFAULT_PAGE_SIZE = 10
MAX_PAGE_SIZE = 100


# ==========================================================
# Product
# ==========================================================

LOW_STOCK_THRESHOLD = 5


# ==========================================================
# JWT
# ==========================================================

TOKEN_TYPE = "bearer"


# ==========================================================
# Messages
# ==========================================================

SUCCESS = "Success"

NOT_FOUND = "Resource not found."

UNAUTHORIZED = "Unauthorized."

FORBIDDEN = "Permission denied."

INVALID_CREDENTIALS = "Invalid email or password."

ACCOUNT_INACTIVE = "Account is inactive."

PRODUCT_OUT_OF_STOCK = "Product is out of stock."

ORDER_PLACED = "Order placed successfully."

PAYMENT_COMPLETED = "Payment completed successfully."

PAYMENT_FAILED_MESSAGE = "Payment failed."

REVIEW_ADDED = "Review added successfully."