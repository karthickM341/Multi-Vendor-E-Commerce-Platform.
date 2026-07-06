import api from "./api";

// Register
export const registerUser = async (userData) => {
  const response = await api.post("/auth/register", userData);
  return response.data;
};

// Login
export const loginUser = async (credentials) => {
  const formData = new URLSearchParams();

  formData.append("username", credentials.email);
  formData.append("password", credentials.password);

  const response = await api.post(
    "/auth/login",
    formData,
    {
      headers: {
        "Content-Type":
          "application/x-www-form-urlencoded",
      },
    }
  );

  return response.data;
};

// Get Logged-in User
export const getProfile = async () => {
  const response = await api.get("/auth/me");
  return response.data;
};

// Refresh Token
export const refreshToken = async () => {
  const response = await api.post("/auth/refresh");
  return response.data;
};

// Verify Token
export const verifyToken = async () => {
  const response = await api.get("/auth/verify");
  return response.data;
};

// Logout
export const logoutUser = () => {
  localStorage.removeItem("token");
  localStorage.removeItem("user");
};