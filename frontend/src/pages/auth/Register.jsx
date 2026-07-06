import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";

import RegisterForm from "../../components/auth/RegisterForm";
import { registerUser } from "../../services/authService";

const Register = () => {
  const navigate = useNavigate();

  const [loading, setLoading] = useState(false);

  const handleRegister = async (formData) => {
    try {
      setLoading(true);

      await registerUser(formData);

      alert("Registration successful. Please login.");

      navigate("/login");
    } catch (error) {
      alert(
        error.response?.data?.detail ||
        "Registration failed."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <h2 className="mb-2 text-center text-3xl font-bold text-gray-800">
        Create Account
      </h2>

      <p className="mb-6 text-center text-gray-500">
        Join the Multi-Vendor Platform
      </p>

      <RegisterForm
        onSubmit={handleRegister}
        loading={loading}
      />

      <p className="mt-6 text-center text-sm text-gray-600">
        Already have an account?{" "}
        <Link
          to="/login"
          className="font-semibold text-blue-600 hover:underline"
        >
          Login
        </Link>
      </p>
    </>
  );
};

export default Register;