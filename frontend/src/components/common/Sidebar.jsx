import { NavLink } from "react-router-dom";
import {
  FaHome,
  FaBoxOpen,
  FaShoppingCart,
  FaClipboardList,
  FaUser,
} from "react-icons/fa";

const menuItems = [
  {
    name: "Home",
    path: "/customer",
    icon: <FaHome />,
  },
  {
    name: "Products",
    path: "/customer/products",
    icon: <FaBoxOpen />,
  },
  {
    name: "Cart",
    path: "/customer/cart",
    icon: <FaShoppingCart />,
  },
  {
    name: "Orders",
    path: "/customer/orders",
    icon: <FaClipboardList />,
  },
  {
    name: "Profile",
    path: "/customer/profile",
    icon: <FaUser />,
  },
];

const Sidebar = () => {
  return (
    <aside className="w-64 bg-slate-900 text-white flex flex-col shadow-xl">

      {/* Logo */}

      <div className="h-20 flex items-center justify-center border-b border-slate-700">
        <h2 className="text-3xl font-bold text-blue-400">
          MultiVendor
        </h2>
      </div>

      {/* Menu */}

      <nav className="flex-1 px-4 py-6 space-y-3">

        {menuItems.map((item) => (

          <NavLink
            key={item.path}
            to={item.path}
            end={item.path === "/customer"}
            className={({ isActive }) =>
              `flex items-center gap-4 rounded-xl px-4 py-3 text-lg transition-all duration-500
              ${
                isActive
                  ? "bg-blue-600 text-white shadow-lg"
                  : "text-slate-300 hover:bg-slate-800 hover:text-white"
              }`
            }
          >
            <span className="text-xl">
              {item.icon}
            </span>

            {item.name}

          </NavLink>

        ))}

      </nav>

      {/* Bottom */}

      <div className="border-t border-slate-700 p-5">

        <div className="rounded-xl bg-slate-800 p-4">

          <p className="text-sm text-slate-400">
            Customer Panel
          </p>

          <p className="font-semibold">
            MultiVendor
          </p>

        </div>

      </div>

    </aside>
  );
};

export default Sidebar;