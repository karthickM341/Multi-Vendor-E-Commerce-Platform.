import { useState } from "react";
import {
  FaSearch,
  FaEye,
  FaEdit,
  FaTrash,
  FaShoppingCart,
  FaTruck,
  FaCheckCircle,
  FaClock,
} from "react-icons/fa";

const Orders = () => {
  const [search, setSearch] = useState("");

  const orders = [
    {
      id: "#ORD1001",
      customer: "Rahul",
      vendor: "Tech World",
      product: "Gaming Laptop",
      amount: "₹78,999",
      payment: "Paid",
      status: "Delivered",
    },
    {
      id: "#ORD1002",
      customer: "Priya",
      vendor: "Audio Hub",
      product: "Headphones",
      amount: "₹3,499",
      payment: "Paid",
      status: "Shipped",
    },
    {
      id: "#ORD1003",
      customer: "Karthick",
      vendor: "Smart Store",
      product: "Smart Watch",
      amount: "₹5,999",
      payment: "Pending",
      status: "Pending",
    },
    {
      id: "#ORD1004",
      customer: "Arun",
      vendor: "Home Decor",
      product: "Office Chair",
      amount: "₹8,999",
      payment: "Paid",
      status: "Processing",
    },
    {
      id: "#ORD1005",
      customer: "Sanjay",
      vendor: "Digital Store",
      product: "Mechanical Keyboard",
      amount: "₹4,599",
      payment: "Paid",
      status: "Delivered",
    },
  ];

  const filteredOrders = orders.filter((order) =>
    Object.values(order)
      .join(" ")
      .toLowerCase()
      .includes(search.toLowerCase())
  );

  return (
    <div className="space-y-8">

      {/* Header */}

      <div className="rounded-3xl bg-gradient-to-r from-indigo-700 via-blue-700 to-cyan-600 p-8 text-white shadow-xl">

        <h1 className="text-4xl font-bold">
          Orders Management
        </h1>

        <p className="mt-2 text-blue-100">
          Monitor and manage all marketplace orders.
        </p>

      </div>

      {/* Statistics */}

      <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-4">

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex justify-between">

            <div>

              <p className="text-gray-500">
                Total Orders
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                15,682
              </h2>

            </div>

            <div className="rounded-xl bg-blue-600 p-4 text-white">

              <FaShoppingCart size={24} />

            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex justify-between">

            <div>

              <p className="text-gray-500">
                Delivered
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                11,984
              </h2>

            </div>

            <div className="rounded-xl bg-green-600 p-4 text-white">

              <FaCheckCircle size={24} />

            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex justify-between">

            <div>

              <p className="text-gray-500">
                Shipping
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                2,814
              </h2>

            </div>

            <div className="rounded-xl bg-orange-500 p-4 text-white">

              <FaTruck size={24} />

            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex justify-between">

            <div>

              <p className="text-gray-500">
                Pending
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                884
              </h2>

            </div>

            <div className="rounded-xl bg-red-500 p-4 text-white">

              <FaClock size={24} />

            </div>

          </div>

        </div>

      </div>

      {/* Search */}

      <div className="rounded-2xl bg-white p-6 shadow-lg">

        <div className="relative">

          <FaSearch className="absolute left-4 top-4 text-gray-400" />

          <input
            type="text"
            placeholder="Search orders..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="w-full rounded-xl border py-3 pl-12 pr-4 outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-200"
          />

        </div>

      </div>

      {/* Orders Table */}

      <div className="overflow-hidden rounded-2xl bg-white shadow-lg">

        <div className="overflow-x-auto">

          <table className="min-w-full">

            <thead className="bg-slate-100">

              <tr>

                <th className="px-6 py-4 text-left">Order ID</th>
                <th className="px-6 py-4 text-left">Customer</th>
                <th className="px-6 py-4 text-left">Vendor</th>
                <th className="px-6 py-4 text-left">Product</th>
                <th className="px-6 py-4 text-left">Amount</th>
                <th className="px-6 py-4 text-left">Payment</th>
                <th className="px-6 py-4 text-left">Status</th>
                <th className="px-6 py-4 text-center">Actions</th>

              </tr>

            </thead>

            <tbody>

              {filteredOrders.map((order) => (

                <tr
                  key={order.id}
                  className="border-b hover:bg-blue-50 transition"
                >

                  <td className="px-6 py-5 font-semibold">
                    {order.id}
                  </td>

                  <td className="px-6">
                    {order.customer}
                  </td>

                  <td className="px-6">
                    {order.vendor}
                  </td>

                  <td className="px-6">
                    {order.product}
                  </td>

                  <td className="px-6 font-semibold text-blue-600">
                    {order.amount}
                  </td>

                  <td className="px-6">

                    <span
                      className={`rounded-full px-3 py-1 text-sm font-semibold ${
                        order.payment === "Paid"
                          ? "bg-green-100 text-green-700"
                          : "bg-yellow-100 text-yellow-700"
                      }`}
                    >
                      {order.payment}
                    </span>

                  </td>

                  <td className="px-6">

                    <span
                      className={`rounded-full px-3 py-1 text-sm font-semibold ${
                        order.status === "Delivered"
                          ? "bg-green-100 text-green-700"
                          : order.status === "Shipped"
                          ? "bg-blue-100 text-blue-700"
                          : order.status === "Processing"
                          ? "bg-purple-100 text-purple-700"
                          : "bg-orange-100 text-orange-700"
                      }`}
                    >
                      {order.status}
                    </span>

                  </td>

                  <td className="px-6">

                    <div className="flex justify-center gap-2">

                      <button className="rounded-lg bg-blue-600 p-2 text-white hover:bg-blue-700">
                        <FaEye />
                      </button>

                      <button className="rounded-lg bg-green-600 p-2 text-white hover:bg-green-700">
                        <FaEdit />
                      </button>

                      <button className="rounded-lg bg-red-600 p-2 text-white hover:bg-red-700">
                        <FaTrash />
                      </button>

                    </div>

                  </td>

                </tr>

              ))}

            </tbody>

          </table>

        </div>

      </div>

    </div>
  );
};

export default Orders;