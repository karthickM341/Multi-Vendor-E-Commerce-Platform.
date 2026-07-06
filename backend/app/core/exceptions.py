from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse


# ==========================================================
# Base Application Exception
# ==========================================================

class AppException(Exception):
    """
    Base exception for application.
    """

    def __init__(
        self,
        message: str,
        status_code: int = status.HTTP_400_BAD_REQUEST,
    ):
        self.message = message
        self.status_code = status_code


# ==========================================================
# Authentication
# ==========================================================

class AuthenticationException(AppException):
    def __init__(self, message="Authentication failed"):
        super().__init__(
            message,
            status.HTTP_401_UNAUTHORIZED,
        )


class AuthorizationException(AppException):
    def __init__(self, message="Permission denied"):
        super().__init__(
            message,
            status.HTTP_403_FORBIDDEN,
        )


# ==========================================================
# User
# ==========================================================

class UserNotFoundException(AppException):
    def __init__(self):
        super().__init__(
            "User not found.",
            status.HTTP_404_NOT_FOUND,
        )


class UserAlreadyExistsException(AppException):
    def __init__(self):
        super().__init__(
            "Email already exists.",
            status.HTTP_409_CONFLICT,
        )


# ==========================================================
# Vendor
# ==========================================================

class VendorNotFoundException(AppException):
    def __init__(self):
        super().__init__(
            "Vendor not found.",
            status.HTTP_404_NOT_FOUND,
        )


# ==========================================================
# Product
# ==========================================================

class ProductNotFoundException(AppException):
    def __init__(self):
        super().__init__(
            "Product not found.",
            status.HTTP_404_NOT_FOUND,
        )


class OutOfStockException(AppException):
    def __init__(self):
        super().__init__(
            "Product is out of stock.",
            status.HTTP_400_BAD_REQUEST,
        )


# ==========================================================
# Category
# ==========================================================

class CategoryNotFoundException(AppException):
    def __init__(self):
        super().__init__(
            "Category not found.",
            status.HTTP_404_NOT_FOUND,
        )


# ==========================================================
# Cart
# ==========================================================

class CartException(AppException):
    def __init__(self, message="Cart operation failed"):
        super().__init__(
            message,
            status.HTTP_400_BAD_REQUEST,
        )


# ==========================================================
# Orders
# ==========================================================

class OrderNotFoundException(AppException):
    def __init__(self):
        super().__init__(
            "Order not found.",
            status.HTTP_404_NOT_FOUND,
        )


class InvalidOrderStatusException(AppException):
    def __init__(self):
        super().__init__(
            "Invalid order status.",
            status.HTTP_400_BAD_REQUEST,
        )


# ==========================================================
# Payment
# ==========================================================

class PaymentFailedException(AppException):
    def __init__(self):
        super().__init__(
            "Payment failed.",
            status.HTTP_400_BAD_REQUEST,
        )


class PaymentNotFoundException(AppException):
    def __init__(self):
        super().__init__(
            "Payment not found.",
            status.HTTP_404_NOT_FOUND,
        )


# ==========================================================
# Review
# ==========================================================

class ReviewNotFoundException(AppException):
    def __init__(self):
        super().__init__(
            "Review not found.",
            status.HTTP_404_NOT_FOUND,
        )


# ==========================================================
# Exception Handler
# ==========================================================

def app_exception_handler(
    request: Request,
    exc: AppException,
):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "message": exc.message,
        },
    )


# ==========================================================
# Register Exception Handlers
# ==========================================================

def register_exception_handlers(app: FastAPI):
    """
    Register all custom exception handlers.
    """

    app.add_exception_handler(
        AppException,
        app_exception_handler,
    )