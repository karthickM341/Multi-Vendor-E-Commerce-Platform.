import { useState } from "react";
import {
  FaSearch,
  FaPlus,
  FaEdit,
  FaTrash,
  FaStar,
  FaBoxes,
} from "react-icons/fa";

const Products = () => {
  const [search, setSearch] = useState("");
  const [category, setCategory] = useState("All");

  const products = [
    {
      id: 1,
      name: "Gaming Laptop",
      category: "Electronics",
      price: 78999,
      stock: 25,
      rating: 4.8,
      image: "https://picsum.photos/400/300?1",
    },
    {
      id: 2,
      name: "Wireless Headphones",
      category: "Electronics",
      price: 3499,
      stock: 40,
      rating: 4.7,
      image: "https://picsum.photos/400/300?2",
    },
    {
      id: 3,
      name: "Smart Watch",
      category: "Accessories",
      price: 5999,
      stock: 12,
      rating: 4.6,
      image: "https://picsum.photos/400/300?3",
    },
    {
      id: 4,
      name: "Office Chair",
      category: "Furniture",
      price: 8999,
      stock: 8,
      rating: 4.9,
      image: "https://picsum.photos/400/300?4",
    },
    {
      id: 5,
      name: "Bluetooth Speaker",
      category: "Accessories",
      price: 2999,
      stock: 30,
      rating: 4.5,
      image: "https://picsum.photos/400/300?5",
    },
    {
      id: 6,
      name: "Mechanical Keyboard",
      category: "Computers",
      price: 4599,
      stock: 20,
      rating: 4.8,
      image: "https://picsum.photos/400/300?6",
    },
  ];

  const filteredProducts = products.filter((product) => {
    const matchesSearch = product.name
      .toLowerCase()
      .includes(search.toLowerCase());

    const matchesCategory =
      category === "All" || product.category === category;

    return matchesSearch && matchesCategory;
  });

  return (
    <div className="space-y-8">

      {/* Header */}

      <div className="rounded-3xl bg-gradient-to-r from-blue-700 to-indigo-700 p-8 text-white shadow-xl">

        <div className="flex flex-col gap-5 lg:flex-row lg:items-center lg:justify-between">

          <div>

            <h1 className="text-4xl font-bold">
              My Products
            </h1>

            <p className="mt-2 text-blue-100">
              Manage your products efficiently.
            </p>

          </div>

          <button className="flex items-center gap-2 rounded-xl bg-white px-6 py-3 font-semibold text-blue-700 hover:scale-105 transition">

            <FaPlus />

            Add Product

          </button>

        </div>

      </div>

      {/* Search */}

      <div className="rounded-2xl bg-white p-6 shadow-lg">

        <div className="flex flex-col gap-4 lg:flex-row">

          <div className="relative flex-1">

            <FaSearch className="absolute left-4 top-4 text-gray-400" />

            <input
              type="text"
              placeholder="Search product..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              className="w-full rounded-xl border py-3 pl-11 pr-4 focus:border-blue-500 focus:ring-2 focus:ring-blue-200 outline-none"
            />

          </div>

          <select
            value={category}
            onChange={(e) =>
              setCategory(e.target.value)
            }
            className="rounded-xl border px-5 py-3 focus:border-blue-500"
          >
            <option>All</option>
            <option>Electronics</option>
            <option>Accessories</option>
            <option>Furniture</option>
            <option>Computers</option>
          </select>

        </div>

      </div>

      {/* Products */}

      <div className="grid gap-7 md:grid-cols-2 xl:grid-cols-3">

        {filteredProducts.map((product) => (

          <div
            key={product.id}
            className="overflow-hidden rounded-3xl bg-white shadow-lg transition duration-300 hover:-translate-y-2 hover:shadow-2xl"
          >

            <img
              src={product.image}
              alt={product.name}
              className="h-60 w-full object-cover"
            />

            <div className="p-6">

              <span className="rounded-full bg-blue-100 px-3 py-1 text-sm font-medium text-blue-700">

                {product.category}

              </span>

              <h2 className="mt-4 text-2xl font-bold">

                {product.name}

              </h2>

              <div className="mt-3 flex items-center gap-2">

                <FaStar className="text-yellow-500" />

                <span className="font-semibold">

                  {product.rating}

                </span>

              </div>

              <div className="mt-4 flex items-center justify-between">

                <h3 className="text-3xl font-bold text-blue-600">

                  ₹{product.price.toLocaleString()}

                </h3>

                <div className="flex items-center gap-2">

                  <FaBoxes className="text-green-600" />

                  <span>

                    {product.stock} pcs

                  </span>

                </div>

              </div>

              <div className="mt-6 flex gap-3">

                <button className="flex-1 rounded-xl bg-blue-600 py-3 font-semibold text-white transition hover:bg-blue-700">

                  <FaEdit className="mr-2 inline" />

                  Edit

                </button>

                <button className="flex-1 rounded-xl bg-red-600 py-3 font-semibold text-white transition hover:bg-red-700">

                  <FaTrash className="mr-2 inline" />

                  Delete

                </button>

              </div>

            </div>

          </div>

        ))}

      </div>

    </div>
  );
};

export default Products;