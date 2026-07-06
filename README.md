# Multi-Vendor E-Commerce Platform

A full-stack Multi-Vendor E-Commerce Platform developed using **FastAPI**, **React.js**, **MySQL**, and **JWT Authentication**. The platform supports multiple user roles including **Admin**, **Vendor**, and **Customer**, with secure authentication, product management, order management, payment management, and responsive dashboards.

# Features

## Authentication
- User Registration
- User Login
- JWT Authentication
- Protected Routes
- Role-Based Access Control (RBAC)
- Logout

# Admin Module

- Dashboard
- User Management
- Vendor Management
- Category Management
- Product Management
- Order Management
- Payment Management
- Review Management

# Vendor Module

- Vendor Dashboard
- Product Management
- Add Product
- Order Management
- Payment Dashboard

# Customer Module

- Home Page
- Browse Products
- Product Details
- Shopping Cart
- Checkout
- Orders
- User Profile

# Frontend Features

- Professional Dashboard UI
- Responsive Design
- Gradient Cards
- Product Cards
- Search Functionality
- Statistics Cards
- Category Section
- Featured Products
- Sidebar Navigation
- Navbar
- Footer
- Protected Routes

# Backend Features

- FastAPI REST APIs
- SQLAlchemy ORM
- MySQL Database
- JWT Authentication
- Password Hashing
- CRUD Operations
- Modular Project Structure
- Pydantic Validation
- Role-Based Authorization


# Tech Stack

## Frontend

- React.js
- React Router DOM
- Axios
- Tailwind CSS
- React Icons
- Vite

## Backend

- FastAPI
- SQLAlchemy
- Pydantic
- MySQL
- Uvicorn
- Passlib
- Python-Jose

---

# 📂 Project Structure

```
E-Commerce_phase-1/

│
├── backend/
│   ├── app/
│   │
│   ├── api/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   ├── database/
│   ├── core/
│   └── main.py
│
├── frontend/
│   ├── src/
│   │
│   ├── pages/
│   │   ├── admin/
│   │   ├── vendor/
│   │   ├── customer/
│   │   └── auth/
│   │
│   ├── components/
│   ├── layouts/
│   ├── routes/
│   ├── services/
│   ├── utils/
│   └── App.jsx
│
└── README.md
```

# User Roles

| Role | Permissions |
|------|-------------|
| Admin | Manage users, vendors, categories, products, orders, payments and reviews |
| Vendor | Manage products, orders and payments |
| Customer | Browse products, add to cart, checkout and manage profile |

---

# 📸 Application Modules

### Authentication
- Login
- Register

### Admin
- Dashboard
- Users
- Vendors
- Categories
- Products
- Orders
- Payments
- Reviews

### Vendor
- Dashboard
- Products
- Add Product
- Orders
- Payments

### Customer
- Home
- Products
- Product Details
- Cart
- Checkout
- Orders
- Profile

# Installation

## Backend

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

## Frontend

```bash
cd frontend

npm install

npm run dev
```


# Default URLs

Frontend

```
http://localhost:5173
```

Backend

```
http://127.0.0.1:8000
```

Swagger API

```
http://127.0.0.1:8000/docs
```
# Authentication

The project uses **JWT (JSON Web Token)** authentication.

After successful login:

- Access Token is generated
- Protected routes are secured
- User role is validated before accessing modules

# Future Enhancements

- Wishlist
- Product Search API
- Inventory Management
- Email Notifications
- Payment Gateway Integration
- Order Tracking
- Product Reviews
- Coupon System
- AI Product Recommendation
- Sales Analytics Dashboard
- Docker Deployment
- Cloud Deployment (AWS/Azure)

# Developed By

**Karthick**

Multi-Vendor E-Commerce Platform using FastAPI & React.

---

# 📄 License

This project is developed for educational and portfolio purposes.
