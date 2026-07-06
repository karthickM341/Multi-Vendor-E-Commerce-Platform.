import { useState } from "react";
import {
  FaSearch,
  FaUserPlus,
  FaUsers,
  FaUserShield,
  FaStore,
  FaUser,
  FaEye,
  FaEdit,
  FaTrash,
} from "react-icons/fa";

const Users = () => {
  const [search, setSearch] = useState("");

  const users = [
    {
      id: 1,
      name: "Karthick",
      email: "karthick@gmail.com",
      role: "Customer",
      phone: "+91 9876543210",
      status: "Active",
    },
    {
      id: 2,
      name: "Rahul",
      email: "rahul@gmail.com",
      role: "Vendor",
      phone: "+91 9876543211",
      status: "Active",
    },
    {
      id: 3,
      name: "Priya",
      email: "priya@gmail.com",
      role: "Admin",
      phone: "+91 9876543212",
      status: "Active",
    },
    {
      id: 4,
      name: "Arun",
      email: "arun@gmail.com",
      role: "Customer",
      phone: "+91 9876543213",
      status: "Inactive",
    },
    {
      id: 5,
      name: "Sanjay",
      email: "sanjay@gmail.com",
      role: "Vendor",
      phone: "+91 9876543214",
      status: "Active",
    },
  ];

  const filteredUsers = users.filter((user) =>
    Object.values(user)
      .join(" ")
      .toLowerCase()
      .includes(search.toLowerCase())
  );

  return (
    <div className="space-y-8">

      {/* Header */}

      <div className="rounded-3xl bg-gradient-to-r from-sky-700 via-blue-700 to-indigo-700 p-8 text-white shadow-xl">

        <div className="flex flex-col gap-5 lg:flex-row lg:items-center lg:justify-between">

          <div>

            <h1 className="text-4xl font-bold">
              User Management
            </h1>

            <p className="mt-2 text-blue-100">
              Manage customers, vendors and administrators.
            </p>

          </div>

          <button className="flex items-center gap-2 rounded-xl bg-white px-6 py-3 font-semibold text-blue-700 transition hover:scale-105">

            <FaUserPlus />

            Add User

          </button>

        </div>

      </div>

      {/* KPI Cards */}

      <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-4">

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex justify-between">

            <div>

              <p className="text-gray-500">
                Total Users
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                12,548
              </h2>

            </div>

            <div className="rounded-xl bg-blue-600 p-4 text-white">

              <FaUsers size={24} />

            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex justify-between">

            <div>

              <p className="text-gray-500">
                Customers
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                10,234
              </h2>

            </div>

            <div className="rounded-xl bg-green-600 p-4 text-white">

              <FaUser size={24} />

            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex justify-between">

            <div>

              <p className="text-gray-500">
                Vendors
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                248
              </h2>

            </div>

            <div className="rounded-xl bg-orange-500 p-4 text-white">

              <FaStore size={24} />

            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex justify-between">

            <div>

              <p className="text-gray-500">
                Admins
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                8
              </h2>

            </div>

            <div className="rounded-xl bg-purple-600 p-4 text-white">

              <FaUserShield size={24} />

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
            placeholder="Search users..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="w-full rounded-xl border py-3 pl-12 pr-4 outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-200"
          />

        </div>

      </div>

      {/* Users Table */}

      <div className="overflow-hidden rounded-2xl bg-white shadow-lg">

        <div className="overflow-x-auto">

          <table className="min-w-full">

            <thead className="bg-slate-100">

              <tr>

                <th className="px-6 py-4 text-left">User</th>
                <th className="px-6 py-4 text-left">Email</th>
                <th className="px-6 py-4 text-left">Phone</th>
                <th className="px-6 py-4 text-left">Role</th>
                <th className="px-6 py-4 text-left">Status</th>
                <th className="px-6 py-4 text-center">Actions</th>

              </tr>

            </thead>

            <tbody>

              {filteredUsers.map((user) => (

                <tr
                  key={user.id}
                  className="border-b hover:bg-blue-50 transition"
                >

                  <td className="px-6 py-5">

                    <div className="flex items-center gap-3">

                      <div className="flex h-10 w-10 items-center justify-center rounded-full bg-blue-100 font-bold text-blue-600">

                        {user.name.charAt(0)}

                      </div>

                      <span className="font-semibold">
                        {user.name}
                      </span>

                    </div>

                  </td>

                  <td className="px-6">
                    {user.email}
                  </td>

                  <td className="px-6">
                    {user.phone}
                  </td>

                  <td className="px-6">

                    <span
                      className={`rounded-full px-3 py-1 text-sm font-semibold ${
                        user.role === "Admin"
                          ? "bg-purple-100 text-purple-700"
                          : user.role === "Vendor"
                          ? "bg-orange-100 text-orange-700"
                          : "bg-blue-100 text-blue-700"
                      }`}
                    >
                      {user.role}
                    </span>

                  </td>

                  <td className="px-6">

                    <span
                      className={`rounded-full px-3 py-1 text-sm font-semibold ${
                        user.status === "Active"
                          ? "bg-green-100 text-green-700"
                          : "bg-red-100 text-red-700"
                      }`}
                    >
                      {user.status}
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

export default Users;