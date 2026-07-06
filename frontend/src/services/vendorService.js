import api from "./api";

// Get All Vendors
export const getVendors = async () => {
  const response = await api.get("/vendors");
  return response.data;
};

// Get Vendor By ID
export const getVendor = async (vendorId) => {
  const response = await api.get(`/vendors/${vendorId}`);
  return response.data;
};

// Create Vendor
export const createVendor = async (vendorData) => {
  const response = await api.post("/vendors", vendorData);
  return response.data;
};

// My Vendor Profile
export const getMyVendor = async () => {
  const response = await api.get("/vendors/me");
  return response.data;
};

// Update Vendor
export const updateVendor = async (vendorData) => {
  const response = await api.put("/vendors/me", vendorData);
  return response.data;
};

// Vendor Dashboard
export const getVendorDashboard = async () => {
  const response = await api.get("/vendors/dashboard");
  return response.data;
};

// Approve Vendor
export const approveVendor = async (vendorId) => {
  const response = await api.put(
    `/vendors/${vendorId}/approve`
  );
  return response.data;
};

// Reject Vendor
export const rejectVendor = async (vendorId) => {
  const response = await api.put(
    `/vendors/${vendorId}/reject`
  );
  return response.data;
};