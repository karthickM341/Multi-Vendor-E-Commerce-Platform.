import {
  FaBell,
  FaSearch,
  FaUserCircle,
  FaSignOutAlt,
} from "react-icons/fa";

import { useAuth } from "../../context/AuthContext";

const Navbar = () => {

  const { user } = useAuth();

  return (

    <header className="bg-white h-20 shadow flex items-center justify-between px-8">

      {/* Left */}

      <div>

        <h1 className="text-2xl font-bold text-blue-600">
          MultiVendor
        </h1>

      </div>

      {/* Search */}

      <div className="relative w-96">

        <FaSearch className="absolute right-6 top-2 text-gray-400" />

        <input
          placeholder="Search products..."
          className="w-full rounded-full border py-3 pl-12 pr-4 focus:ring-2 focus:ring-blue-500 outline-none"
        />

      </div>

      {/* Right */}

      <div className="flex items-center gap-6">

        <button className="relative">

          <FaBell
            className="text-2xl text-gray-600"
          />

          <span className="absolute -top-1 -right-1 h-3 w-3 rounded-full bg-red-500"></span>

        </button>

        <div className="flex items-center gap-3">

          <FaUserCircle className="text-5xl text-blue-600" />

          <div>

            <p className="font-semibold">
              {user?.full_name}
            </p>

            <p className="text-sm text-gray-500">
              {user?.role}
            </p>

          </div>

        </div>

        <button className="rounded-lg bg-red-500 px-5 py-2 text-white hover:bg-red-600">

          <FaSignOutAlt />

        </button>

      </div>

    </header>

  );
};

export default Navbar;