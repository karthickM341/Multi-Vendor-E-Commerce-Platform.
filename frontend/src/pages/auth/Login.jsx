import { Link, useNavigate } from "react-router-dom";
import {
  FaStore,
  FaChartLine,
  FaShieldAlt,
  FaUsers,
} from "react-icons/fa";

import { useAuth } from "../../context/AuthContext";
import { loginUser } from "../../services/authService";
import LoginForm from "../../components/auth/LoginForm";

const Login = () => {
  const navigate = useNavigate();
  const { login } = useAuth();

  const handleLogin = async (formData) => {
    console.log("handleLogin called");
    console.log(formData);
  try {
    const response = await loginUser(formData);

    console.log("LOGIN RESPONSE");
    console.log(response);

    // Save user & token in AuthContext
    login(response.user, response.access_token);

    // Redirect based on role
    console.log("Role:", response.user.role);

    switch (response.user.role) {
      case "ADMIN":
        navigate("/admin/dashboard");
        break;

      case "VENDOR":
        navigate("/vendor/dashboard");
        break;

      default:
        navigate("/customer");
    }
  } catch (error) {
    console.error(error);
    alert("Invalid email or password");
  }
};

  const features = [
    {
      icon: <FaStore />,
      title: "Multi Vendor Marketplace",
    },
    {
      icon: <FaChartLine />,
      title: "Business Analytics",
    },
    {
      icon: <FaShieldAlt />,
      title: "Enterprise Security",
    },
    {
      icon: <FaUsers />,
      title: "Customer Management",
    },
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-100 via-blue-50 to-indigo-100">

      <div className="mx-auto flex min-h-screen max-w-9xl items-center justify-center px-6 py-14">

        <div className="grid min-h-screen  w-full overflow-hidden rounded-1xl bg-white shadow-2xl md:grid-cols-2">

          {/* LEFT */}

          <div className="absolute top-10 left-10 h-52 w-52 rounded-full bg-blue-500/20 blur-3xl"></div>

            <div className="absolute bottom-0 right-0 h-72 w-72 rounded-full bg-indigo-500/20 blur-3xl"></div>

             <div className="hidden bg-gradient-to-br from-blue-700 via-blue-800 to-indigo-900 p-10 text-white md:flex lg:flex-col lg:justify-center">

            <span className="mb-10 w-fit rounded-full bg-white/20 px-4 py-4 text-sm">
            
            </span>

            <h1 className="text-7xl font-extrabold tracking-tight">
              MultiVendor
            </h1>

            <p className="mb-12 text-lg text-blue-100">
              Professional Multi-Vendor E-Commerce Platform
            </p>

            <div className="space-y-12">

              {features.map((item, index) => (

                <div
                  key={index}
                  className="flex items-center gap-6 rounded-xl bg-white/15 backdrop-blur-lg border border-white/10 rounded-2xl shadow-lg p-6 backdrop-blur"
                >
                  <div className="text-2xl">
                    {item.icon}
                  </div>

                  <h3 className="font-semibold">
                    {item.title}
                  </h3>

                </div>

              ))}

            </div>

          </div>

          {/* RIGHT */}

          <div className="flex items-center justify-center p-8 lg:p-10">

            <div className="w-full max-w-lg">

              <h2 className="mb-2 text-6xl font-extrabold text-slate-900">
                Welcome Back
              </h2>

              <p className="mb-10 text-lg text-gray-500">
                Sign in to continue
              </p>

              <LoginForm onSubmit={handleLogin} />

              <p className="mt-10 text-center text-gray-600">
                Don't have an account?{" "}
                <Link
                  to="/register"
                  className="font-semibold text-blue-600 hover:text-blue-700"
                >
                  Register
                </Link>
              </p>

            </div>

          </div>

        </div>

      </div>

    </div>
  );
};

export default Login;