from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import Base, engine
from app.api.auth import router as auth_router
from app.api.users import router as users_router
from app.api.vendors import router as vendors_router
from app.api.categories import router as categories_router
from app.api.products import router as products_router
from app.api.cart import router as cart_router
from app.api.orders import router as orders_router
from app.api.payments import router as payments_router
from app.api.reviews import router as reviews_router
from app.api.admin import router as admin_router
from app.middleware.request_logger import RequestLoggerMiddleware


# Create Database Tables

Base.metadata.create_all(bind=engine)

# FastAPI Application

app = FastAPI(
    title="Multi-Vendor E-Commerce Platform",
    version="1.0.0",
    description="Backend API for a Multi-Vendor E-Commerce Platform",
)

# Middleware

app.add_middleware(RequestLoggerMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # Change this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(vendors_router)
app.include_router(categories_router)
app.include_router(products_router)
app.include_router(cart_router)
app.include_router(orders_router)
app.include_router(payments_router)
app.include_router(reviews_router)
app.include_router(admin_router)


# Root Endpoint

@app.get("/")
def root():
    return {
        "message": "Welcome to Multi-Vendor E-Commerce Platform API",
        "version": "1.0.0",
        "docs": "/docs",
    }


# Health Check

@app.get("/health")
def health_check():
    return {
        "status": "OK",
        "message": "API is running successfully."
    }