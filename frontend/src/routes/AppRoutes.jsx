import { Routes, Route } from "react-router-dom";

// Layouts
import AuthLayout from "../layouts/AuthLayout";
import AdminLayout from "../layouts/AdminLayout";
import VendorLayout from "../layouts/VendorLayout";
import CustomerLayout from "../layouts/CustomerLayout";

// Protected Route
import ProtectedRoute from "./ProtectedRoute";

// Auth Pages
import Login from "../pages/auth/Login";
import Register from "../pages/auth/Register";

// Admin Pages
import Dashboard from "../pages/admin/Dashboard";
import Users from "../pages/admin/Users";
import Vendors from "../pages/admin/Vendors";
import Categories from "../pages/admin/Categories";
import Products from "../pages/admin/Products";
import Orders from "../pages/admin/Orders";
import Payments from "../pages/admin/Payments";
import Reviews from "../pages/admin/Reviews";

// Vendor Pages
import VendorDashboard from "../pages/vendor/Dashboard";
import VendorProducts from "../pages/vendor/Products";
import AddProduct from "../pages/vendor/AddProduct";
import VendorOrders from "../pages/vendor/Orders";
import VendorPayments from "../pages/vendor/Payments";

// Customer Pages
import Home from "../pages/customer/Home";
import CustomerProducts from "../pages/customer/Products";
import ProductDetails from "../pages/customer/ProductDetails";
import Cart from "../pages/customer/Cart";
import Checkout from "../pages/customer/Checkout";
import CustomerOrders from "../pages/customer/Orders";
import Profile from "../pages/customer/Profile";

const AppRoutes = () => {
  return (
    
      <Routes>

        {/* Authentication */}
        <Route element={<AuthLayout />}>
          <Route path="/" element={<Login />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
        </Route>

        {/* Admin */}
        <Route
          path="/admin"
          element={
            <ProtectedRoute>
              <AdminLayout />
            </ProtectedRoute>
          }
        >
          <Route path="dashboard" element={<Dashboard />} />
          <Route path="users" element={<Users />} />
          <Route path="vendors" element={<Vendors />} />
          <Route path="categories" element={<Categories />} />
          <Route path="products" element={<Products />} />
          <Route path="orders" element={<Orders />} />
          <Route path="payments" element={<Payments />} />
          <Route path="reviews" element={<Reviews />} />
        </Route>

        {/* Vendor */}
        <Route
          path="/vendor"
          element={
            <ProtectedRoute>
              <VendorLayout />
            </ProtectedRoute>
          }
        >
          <Route path="dashboard" element={<VendorDashboard />} />
          <Route path="products" element={<VendorProducts />} />
          <Route path="add-product" element={<AddProduct />} />
          <Route path="orders" element={<VendorOrders />} />
          <Route path="payments" element={<VendorPayments />} />
        </Route>

        {/* Customer */}
        <Route
          path="/customer"
          element={
            <ProtectedRoute>
              <CustomerLayout />
            </ProtectedRoute>
          }
        >
          <Route index element={<Home />} />
          <Route path="products" element={<CustomerProducts />} />
          <Route path="products/:id" element={<ProductDetails />} />
          <Route path="cart" element={<Cart />} />
          <Route path="checkout" element={<Checkout />} />
          <Route path="orders" element={<CustomerOrders />} />
          <Route path="profile" element={<Profile />} />
        </Route>

      </Routes>

  );
};

export default AppRoutes;