import { useState } from "react";
import {
  FaPlus,
  FaSearch,
  FaEdit,
  FaTrash,
  FaTags,
  FaBoxOpen,
  FaCheckCircle,
} from "react-icons/fa";

const Categories = () => {
  const [search, setSearch] = useState("");

  const categories = [
    {
      id: 1,
      name: "Electronics",
      products: 1540,
      status: "Active",
      created: "01 Jan 2026",
    },
    {
      id: 2,
      name: "Fashion",
      products: 985,
      status: "Active",
      created: "05 Jan 2026",
    },
    {
      id: 3,
      name: "Furniture",
      products: 450,
      status: "Active",
      created: "12 Jan 2026",
    },
    {
      id: 4,
      name: "Sports",
      products: 680,
      status: "Inactive",
      created: "15 Jan 2026",
    },
    {
      id: 5,
      name: "Accessories",
      products: 740,
      status: "Active",
      created: "18 Jan 2026",
    },
  ];

  const filtered = categories.filter((item) =>
    item.name.toLowerCase().includes(search.toLowerCase())
  );

  return (
    <div className="space-y-8">

      {/* Header */}

      <div className="rounded-3xl bg-gradient-to-r from-indigo-700 via-purple-700 to-blue-700 p-8 text-white shadow-xl">

        <div className="flex flex-col gap-5 md:flex-row md:items-center md:justify-between">

          <div>

            <h1 className="text-4xl font-bold">
              Categories
            </h1>

            <p className="mt-2 text-indigo-100">
              Manage all marketplace categories.
            </p>

          </div>

          <button className="flex items-center gap-2 rounded-xl bg-white px-6 py-3 font-semibold text-indigo-700 transition hover:scale-105">

            <FaPlus />

            Add Category

          </button>

        </div>

      </div>

      {/* KPI */}

      <div className="grid gap-6 md:grid-cols-3">

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex justify-between">

            <div>

              <p className="text-gray-500">
                Total Categories
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                {categories.length}
              </h2>

            </div>

            <div className="rounded-xl bg-indigo-600 p-4 text-white">

              <FaTags size={26} />

            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex justify-between">

            <div>

              <p className="text-gray-500">
                Products
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                4,395
              </h2>

            </div>

            <div className="rounded-xl bg-green-600 p-4 text-white">

              <FaBoxOpen size={26} />

            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex justify-between">

            <div>

              <p className="text-gray-500">
                Active
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                4
              </h2>

            </div>

            <div className="rounded-xl bg-blue-600 p-4 text-white">

              <FaCheckCircle size={26} />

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
            placeholder="Search Category..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="w-full rounded-xl border py-3 pl-12 pr-4 focus:border-indigo-500 focus:ring-2 focus:ring-indigo-200 outline-none"
          />

        </div>

      </div>

      {/* Table */}

      <div className="overflow-hidden rounded-2xl bg-white shadow-lg">

        <div className="overflow-x-auto">

          <table className="min-w-full">

            <thead className="bg-slate-100">

              <tr>

                <th className="px-6 py-4 text-left">Category</th>

                <th className="px-6 py-4 text-left">Products</th>

                <th className="px-6 py-4 text-left">Created</th>

                <th className="px-6 py-4 text-left">Status</th>

                <th className="px-6 py-4 text-center">Actions</th>

              </tr>

            </thead>

            <tbody>

              {filtered.map((item) => (

                <tr
                  key={item.id}
                  className="border-b hover:bg-gray-50"
                >

                  <td className="px-6 py-5 font-semibold">

                    {item.name}

                  </td>

                  <td className="px-6">

                    {item.products}

                  </td>

                  <td className="px-6">

                    {item.created}

                  </td>

                  <td className="px-6">

                    <span
                      className={`rounded-full px-3 py-1 text-sm font-semibold ${
                        item.status === "Active"
                          ? "bg-green-100 text-green-700"
                          : "bg-red-100 text-red-700"
                      }`}
                    >
                      {item.status}
                    </span>

                  </td>

                  <td className="px-6">

                    <div className="flex justify-center gap-3">

                      <button className="rounded-lg bg-blue-600 p-2 text-white hover:bg-blue-700">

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

export default Categories;