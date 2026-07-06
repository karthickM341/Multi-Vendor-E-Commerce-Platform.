import api from "./api";

// Create Review
export const createReview = async (reviewData) => {
  const response = await api.post("/reviews", reviewData);
  return response.data;
};

// Get Product Reviews
export const getProductReviews = async (productId) => {
  const response = await api.get(
    `/reviews/product/${productId}`
  );
  return response.data;
};

// Get Review By ID
export const getReview = async (reviewId) => {
  const response = await api.get(
    `/reviews/${reviewId}`
  );
  return response.data;
};

// Update Review
export const updateReview = async (
  reviewId,
  reviewData
) => {
  const response = await api.put(
    `/reviews/${reviewId}`,
    reviewData
  );
  return response.data;
};

// Delete Review
export const deleteReview = async (reviewId) => {
  const response = await api.delete(
    `/reviews/${reviewId}`
  );
  return response.data;
};

// My Reviews
export const getMyReviews = async () => {
  const response = await api.get(
    "/reviews/customer/me"
  );
  return response.data;
};

// Product Rating
export const getProductRating = async (productId) => {
  const response = await api.get(
    `/reviews/product/${productId}/rating`
  );
  return response.data;
};