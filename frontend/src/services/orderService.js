import api from "./api";

// Checkout
export const checkout = async (orderData) => {
  const response = await api.post("/orders/checkout", orderData);
  return response.data;
};

// Customer Orders
export const getMyOrders = async () => {
  const response = await api.get("/orders/my-orders");
  return response.data;
};

// Vendor Orders
export const getVendorOrders = async () => {
  const response = await api.get("/orders/vendor");
  return response.data;
};

// Admin Orders
export const getAllOrders = async () => {
  const response = await api.get("/orders");
  return response.data;
};

// Get Order Details
export const getOrder = async (orderId) => {
  const response = await api.get(`/orders/${orderId}`);
  return response.data;
};

// Update Order Status
export const updateOrderStatus = async (orderId, data) => {
  const response = await api.put(
    `/orders/${orderId}/status`,
    data
  );
  return response.data;
};

// Cancel Order
export const cancelOrder = async (orderId) => {
  const response = await api.put(
    `/orders/${orderId}/cancel`
  );
  return response.data;
};