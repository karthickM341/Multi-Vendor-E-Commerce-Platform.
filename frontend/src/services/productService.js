import api from "./api";

// Get All Products
export const getProducts = async () => {
  const response = await api.get("/products");
  return response.data;
};

// Get Product By ID
export const getProduct = async (productId) => {
  const response = await api.get(`/products/${productId}`);
  return response.data;
};

// Create Product
export const createProduct = async (productData) => {
  const response = await api.post("/products", productData);
  return response.data;
};

// Update Product
export const updateProduct = async (productId, productData) => {
  const response = await api.put(
    `/products/${productId}`,
    productData
  );
  return response.data;
};

// Delete Product
export const deleteProduct = async (productId) => {
  const response = await api.delete(
    `/products/${productId}`
  );
  return response.data;
};

// Vendor Products
export const getVendorProducts = async () => {
  const response = await api.get("/products/vendor/me");
  return response.data;
};

// Update Product Stock
export const updateProductStock = async (
  productId,
  stockData
) => {
  const response = await api.patch(
    `/products/${productId}/stock`,
    stockData
  );
  return response.data;
};