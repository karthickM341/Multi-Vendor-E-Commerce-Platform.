import api from "./api";

// Make Payment
export const makePayment = async (paymentData) => {
  const response = await api.post("/payments/pay", paymentData);
  return response.data;
};

// Get Payment Status
export const getPaymentStatus = async (orderId) => {
  const response = await api.get(`/payments/${orderId}`);
  return response.data;
};

// Customer Payment History
export const getMyPayments = async () => {
  const response = await api.get("/payments/history/me");
  return response.data;
};

// Retry Payment
export const retryPayment = async (orderId) => {
  const response = await api.post(`/payments/retry/${orderId}`);
  return response.data;
};

// Admin - Get All Payments
export const getAllPayments = async () => {
  const response = await api.get("/payments/admin/all");
  return response.data;
};

// Delete Payment
export const deletePayment = async (paymentId) => {
  const response = await api.delete(`/payments/${paymentId}`);
  return response.data;
};