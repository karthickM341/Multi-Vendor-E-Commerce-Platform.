import { useState } from "react";
import {
  FaStore,
  FaSearch,
  FaUserPlus,
  FaEye,
  FaEdit,
  FaTrash,
  FaCheckCircle,
  FaClock,
} from "react-icons/fa";

const Vendors = () => {
  const [search, setSearch] = useState("");

  const vendors = [
    {
      id: 1,
      store: "Tech World",
      owner: "Rahul",
      email: "rahul@gmail.com",
      products: 245,
      revenue: "₹8,45,000",
      rating: "4.9",
      status: "Approved",
    },
    {
      id: 2,
      store: "Fashion Hub",
      owner: "Priya",
      email: "priya@gmail.com",
      products: 180,
      revenue: "₹5,62,000",
      rating: "4.8",
      status: "Approved",
    },
    {
      id: 3,
      store: "Smart Store",
      owner: "Arun",
      email: "arun@gmail.com",
      products: 92,
      revenue: "₹2,18,000",
      rating: "4.5",
      status: "Pending",
    },
    {
      id: 4,
      store: "Digital Zone",
      owner: "Sanjay",
      email: "sanjay@gmail.com",
      products: 310,
      revenue: "₹10,24,000",
      rating: "4.9",
      status: "Approved",
    },
    {
      id: 5,
      store: "Home Decor",
      owner: "Kumar",
      email: "kumar@gmail.com",
      products: 120,
      revenue: "₹3,46,000",
      rating: "4.6",
      status: "Pending",
    },
  ];

  const filtered = vendors.filter((vendor) =>
    Object.values(vendor)
      .join(" ")
      .toLowerCase()
      .includes(search.toLowerCase())
  );

  return (
    <div className="space-y-8">

      {/* Header */}

      <div className="rounded-3xl bg-gradient-to-r from-emerald-700 via-teal-700 to-cyan-700 p-8 text-white shadow-xl">

        <div className="flex flex-col gap-5 lg:flex-row lg:items-center lg:justify-between">

          <div>

            <h1 className="text-4xl font-bold">
              Vendor Management
            </h1>

            <p className="mt-2 text-emerald-100">
              Manage marketplace vendors and approvals.
            </p>

          </div>

          <button className="flex items-center gap-2 rounded-xl bg-white px-6 py-3 font-semibold text-emerald-700 hover:scale-105 transition">

            <FaUserPlus />

            Add Vendor

          </button>

        </div>

      </div>

      {/* Statistics */}

      <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-4">

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex justify-between">

            <div>

              <p className="text-gray-500">
                Total Vendors
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                248
              </h2>

            </div>

            <div className="rounded-xl bg-blue-600 p-4 text-white">

              <FaStore size={24} />

            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex justify-between">

            <div>

              <p className="text-gray-500">
                Approved
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                218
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
                Pending
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                30
              </h2>

            </div>

            <div className="rounded-xl bg-orange-500 p-4 text-white">

              <FaClock size={24} />

            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div>

            <p className="text-gray-500">
              Total Revenue
            </p>

            <h2 className="mt-2 text-3xl font-bold text-green-600">
              ₹1.28 Cr
            </h2>

          </div>

        </div>

      </div>

      {/* Search */}

      <div className="rounded-2xl bg-white p-6 shadow-lg">

        <div className="relative">

          <FaSearch className="absolute left-4 top-4 text-gray-400" />

          <input
            type="text"
            placeholder="Search vendor..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="w-full rounded-xl border py-3 pl-12 pr-4 outline-none focus:border-emerald-500 focus:ring-2 focus:ring-emerald-200"
          />

        </div>

      </div>

      {/* Table */}

      <div className="overflow-hidden rounded-2xl bg-white shadow-lg">

        <div className="overflow-x-auto">

          <table className="min-w-full">

            <thead className="bg-slate-100">

              <tr>

                <th className="px-6 py-4 text-left">Store</th>
                <th className="px-6 py-4 text-left">Owner</th>
                <th className="px-6 py-4 text-left">Email</th>
                <th className="px-6 py-4 text-left">Products</th>
                <th className="px-6 py-4 text-left">Revenue</th>
                <th className="px-6 py-4 text-left">Rating</th>
                <th className="px-6 py-4 text-left">Status</th>
                <th className="px-6 py-4 text-center">Actions</th>

              </tr>

            </thead>

            <tbody>

              {filtered.map((vendor) => (

                <tr
                  key={vendor.id}
                  className="border-b hover:bg-emerald-50 transition"
                >

                  <td className="px-6 py-5 font-semibold">

                    {vendor.store}

                  </td>

                  <td className="px-6">

                    {vendor.owner}

                  </td>

                  <td className="px-6">

                    {vendor.email}

                  </td>

                  <td className="px-6">

                    {vendor.products}

                  </td>

                  <td className="px-6 font-semibold text-green-600">

                    {vendor.revenue}

                  </td>

                  <td className="px-6">

                    ⭐ {vendor.rating}

                  </td>

                  <td className="px-6">

                    <span
                      className={`rounded-full px-3 py-1 text-sm font-semibold ${
                        vendor.status === "Approved"
                          ? "bg-green-100 text-green-700"
                          : "bg-yellow-100 text-yellow-700"
                      }`}
                    >
                      {vendor.status}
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

export default Vendors;