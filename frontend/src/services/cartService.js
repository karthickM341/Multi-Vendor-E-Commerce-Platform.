import api from "./api";

// Get Cart
export const getCart = async () => {
  const response = await api.get("/cart");
  return response.data;
};

// Add Item to Cart
export const addToCart = async (cartData) => {
  const response = await api.post("/cart/add", cartData);
  return response.data;
};

// Update Cart Item
export const updateCartItem = async (productId, cartData) => {
  const response = await api.put(
    `/cart/update/${productId}`,
    cartData
  );
  return response.data;
};

// Remove Cart Item
export const removeCartItem = async (productId) => {
  const response = await api.delete(
    `/cart/remove/${productId}`
  );
  return response.data;
};

// Clear Cart
export const clearCart = async () => {
  const response = await api.delete("/cart/clear");
  return response.data;
};