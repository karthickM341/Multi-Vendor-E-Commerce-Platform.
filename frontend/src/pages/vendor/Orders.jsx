import { useState } from "react";
import {
  FaSearch,
  FaEye,
  FaTruck,
  FaCheckCircle,
  FaClock,
  FaBoxOpen,
} from "react-icons/fa";

const Orders = () => {
  const [search, setSearch] = useState("");

  const orders = [
    {
      id: "#ORD1001",
      customer: "Rahul",
      product: "Gaming Laptop",
      quantity: 1,
      amount: "₹78,999",
      payment: "Paid",
      status: "Delivered",
    },
    {
      id: "#ORD1002",
      customer: "Priya",
      product: "Wireless Headphones",
      quantity: 2,
      amount: "₹6,998",
      payment: "Paid",
      status: "Shipped",
    },
    {
      id: "#ORD1003",
      customer: "Karthick",
      product: "Smart Watch",
      quantity: 1,
      amount: "₹5,999",
      payment: "Pending",
      status: "Pending",
    },
    {
      id: "#ORD1004",
      customer: "Arun",
      product: "Bluetooth Speaker",
      quantity: 3,
      amount: "₹8,997",
      payment: "Paid",
      status: "Delivered",
    },
    {
      id: "#ORD1005",
      customer: "Sanjay",
      product: "Office Chair",
      quantity: 1,
      amount: "₹8,999",
      payment: "Paid",
      status: "Processing",
    },
  ];

  const filteredOrders = orders.filter((order) =>
    order.customer.toLowerCase().includes(search.toLowerCase()) ||
    order.product.toLowerCase().includes(search.toLowerCase()) ||
    order.id.toLowerCase().includes(search.toLowerCase())
  );

  return (
    <div className="space-y-8">

      {/* Header */}

      <div className="rounded-3xl bg-gradient-to-r from-indigo-700 to-blue-700 p-8 text-white shadow-xl">

        <h1 className="text-4xl font-bold">
          Orders Management
        </h1>

        <p className="mt-2 text-indigo-100">
          Track and manage customer orders.
        </p>

      </div>

      {/* Statistics */}

      <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-4">

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex items-center justify-between">

            <div>

              <p className="text-gray-500">
                Total Orders
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                324
              </h2>

            </div>

            <div className="rounded-xl bg-blue-500 p-4 text-white">

              <FaBoxOpen size={24} />

            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex items-center justify-between">

            <div>

              <p className="text-gray-500">
                Delivered
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                210
              </h2>

            </div>

            <div className="rounded-xl bg-green-500 p-4 text-white">

              <FaCheckCircle size={24} />

            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex items-center justify-between">

            <div>

              <p className="text-gray-500">
                Shipping
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                82
              </h2>

            </div>

            <div className="rounded-xl bg-orange-500 p-4 text-white">

              <FaTruck size={24} />

            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex items-center justify-between">

            <div>

              <p className="text-gray-500">
                Pending
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                32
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
            placeholder="Search Order..."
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
                <th className="px-6 py-4 text-left">Product</th>
                <th className="px-6 py-4 text-left">Qty</th>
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
                    {order.product}
                  </td>

                  <td className="px-6">
                    {order.quantity}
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
                      className={`rounded-full px-3 py-1 text-sm font-semibold
                      ${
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

                    <div className="flex justify-center gap-3">

                      <button className="rounded-lg bg-blue-600 p-2 text-white hover:bg-blue-700">

                        <FaEye />

                      </button>

                      <button className="rounded-lg bg-green-600 p-2 text-white hover:bg-green-700">

                        <FaTruck />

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