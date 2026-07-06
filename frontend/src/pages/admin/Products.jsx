import { useState } from "react";
import {
  FaSearch,
  FaEye,
  FaEdit,
  FaTrash,
  FaBoxOpen,
  FaStore,
  FaLayerGroup,
  FaCheckCircle,
} from "react-icons/fa";

const Products = () => {
  const [search, setSearch] = useState("");
  const [category, setCategory] = useState("All");

  const products = [
    {
      id: 1,
      image: "https://picsum.photos/100?1",
      name: "Gaming Laptop",
      vendor: "Tech World",
      category: "Electronics",
      price: "₹78,999",
      stock: 25,
      status: "Active",
    },
    {
      id: 2,
      image: "https://picsum.photos/100?2",
      name: "Wireless Headphones",
      vendor: "Digital Store",
      category: "Accessories",
      price: "₹3,499",
      stock: 80,
      status: "Active",
    },
    {
      id: 3,
      image: "https://picsum.photos/100?3",
      name: "Office Chair",
      vendor: "Furniture Hub",
      category: "Furniture",
      price: "₹8,999",
      stock: 12,
      status: "Inactive",
    },
    {
      id: 4,
      image: "https://picsum.photos/100?4",
      name: "Smart Watch",
      vendor: "Smart Store",
      category: "Electronics",
      price: "₹5,999",
      stock: 45,
      status: "Active",
    },
    {
      id: 5,
      image: "https://picsum.photos/100?5",
      name: "Bluetooth Speaker",
      vendor: "Audio Hub",
      category: "Electronics",
      price: "₹2,999",
      stock: 30,
      status: "Active",
    },
  ];

  const filteredProducts = products.filter((product) => {
    const matchesSearch = Object.values(product)
      .join(" ")
      .toLowerCase()
      .includes(search.toLowerCase());

    const matchesCategory =
      category === "All" || product.category === category;

    return matchesSearch && matchesCategory;
  });

  return (
    <div className="space-y-8">

      {/* Header */}

      <div className="rounded-3xl bg-gradient-to-r from-blue-700 via-indigo-700 to-purple-700 p-8 text-white shadow-xl">

        <div className="flex flex-col gap-5 lg:flex-row lg:items-center lg:justify-between">

          <div>

            <h1 className="text-4xl font-bold">
              Product Management
            </h1>

            <p className="mt-2 text-blue-100">
              Manage products across all vendors.
            </p>

          </div>

          <button className="rounded-xl bg-white px-6 py-3 font-semibold text-blue-700 hover:scale-105 transition">
            Add Product
          </button>

        </div>

      </div>

      {/* KPI */}

      <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-4">

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex justify-between">

            <div>
              <p className="text-gray-500">Products</p>
              <h2 className="mt-2 text-3xl font-bold">8,932</h2>
            </div>

            <div className="rounded-xl bg-blue-600 p-4 text-white">
              <FaBoxOpen size={24} />
            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex justify-between">

            <div>
              <p className="text-gray-500">Categories</p>
              <h2 className="mt-2 text-3xl font-bold">32</h2>
            </div>

            <div className="rounded-xl bg-green-600 p-4 text-white">
              <FaLayerGroup size={24} />
            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex justify-between">

            <div>
              <p className="text-gray-500">Vendors</p>
              <h2 className="mt-2 text-3xl font-bold">248</h2>
            </div>

            <div className="rounded-xl bg-orange-500 p-4 text-white">
              <FaStore size={24} />
            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex justify-between">

            <div>
              <p className="text-gray-500">Active</p>
              <h2 className="mt-2 text-3xl font-bold">8,120</h2>
            </div>

            <div className="rounded-xl bg-emerald-600 p-4 text-white">
              <FaCheckCircle size={24} />
            </div>

          </div>

        </div>

      </div>

      {/* Search */}

      <div className="rounded-2xl bg-white p-6 shadow-lg">

        <div className="flex flex-col gap-4 md:flex-row">

          <div className="relative flex-1">

            <FaSearch className="absolute left-4 top-4 text-gray-400" />

            <input
              type="text"
              placeholder="Search products..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              className="w-full rounded-xl border py-3 pl-12 pr-4 outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-200"
            />

          </div>

          <select
            value={category}
            onChange={(e) => setCategory(e.target.value)}
            className="rounded-xl border px-4 py-3"
          >
            <option>All</option>
            <option>Electronics</option>
            <option>Accessories</option>
            <option>Furniture</option>
          </select>

        </div>

      </div>

      {/* Table */}

      <div className="overflow-hidden rounded-2xl bg-white shadow-lg">

        <div className="overflow-x-auto">

          <table className="min-w-full">

            <thead className="bg-slate-100">

              <tr>

                <th className="px-6 py-4 text-left">Product</th>
                <th className="px-6 py-4 text-left">Vendor</th>
                <th className="px-6 py-4 text-left">Category</th>
                <th className="px-6 py-4 text-left">Price</th>
                <th className="px-6 py-4 text-left">Stock</th>
                <th className="px-6 py-4 text-left">Status</th>
                <th className="px-6 py-4 text-center">Actions</th>

              </tr>

            </thead>

            <tbody>

              {filteredProducts.map((product) => (

                <tr
                  key={product.id}
                  className="border-b hover:bg-blue-50 transition"
                >

                  <td className="px-6 py-4">

                    <div className="flex items-center gap-4">

                      <img
                        src={product.image}
                        alt={product.name}
                        className="h-14 w-14 rounded-xl object-cover"
                      />

                      <span className="font-semibold">
                        {product.name}
                      </span>

                    </div>

                  </td>

                  <td className="px-6">{product.vendor}</td>

                  <td className="px-6">{product.category}</td>

                  <td className="px-6 font-bold text-blue-600">
                    {product.price}
                  </td>

                  <td className="px-6">{product.stock}</td>

                  <td className="px-6">

                    <span
                      className={`rounded-full px-3 py-1 text-sm font-semibold ${
                        product.status === "Active"
                          ? "bg-green-100 text-green-700"
                          : "bg-red-100 text-red-700"
                      }`}
                    >
                      {product.status}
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

export default Products;