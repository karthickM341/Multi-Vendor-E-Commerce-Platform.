import { useState } from "react";
import {
  FaSearch,
  FaShoppingCart,
  FaStar,
  FaFilter,
} from "react-icons/fa";

const Products = () => {
  const [search, setSearch] = useState("");

  const products = [
    {
      id: 1,
      name: "Gaming Laptop",
      category: "Electronics",
      price: 78999,
      rating: 4.8,
      stock: "In Stock",
      image:  "https://images.unsplash.com/photo-1496181133206-80ce9b88a853",
    },
    {
      id: 2,
      name: "Wireless Headphones",
      category: "Electronics",
      price: 3499,
      rating: 4.7,
      stock: "In Stock",
      image:  "https://images.unsplash.com/photo-1505740420928-5e560c06d30e",
    },
    {
      id: 3,
      name: "Smart Watch",
      category: "Accessories",
      price: 5999,
      rating: 4.6,
      stock: "Limited",
      image: "https://images.unsplash.com/photo-1546868871-7041f2a55e12",
    },
    {
      id: 4,
      name: "DSLR Camera",
      category: "Electronics",
      price: 62500,
      rating: 4.9,
      stock: "In Stock",
      image: "https://images.unsplash.com/photo-1516035069371-29a1b244cc32",
    },
    {
      id: 5,
      name: "Running Shoes",
      category: "Sports",
      price: 2999,
      rating: 4.5,
      stock: "In Stock",
      image: "https://images.unsplash.com/photo-1542291026-7eec264c27ff",
    },
    {
      id: 6,
      name: "Bluetooth Speaker",
      category: "Accessories",
      price: 2499,
      rating: 4.4,
      stock: "Limited",
      image: "https://images.unsplash.com/photo-1589003077984-894e133dabab",
    },
    {
      id: 7,
      name: "Office Chair",
      category: "Furniture",
      price: 8999,
      rating: 4.6,
      stock: "In Stock",
      image: "https://images.pexels.com/photos/1957478/pexels-photo-1957478.jpeg",
    },
    {
      id: 8,
      name: "Mechanical Keyboard",
      category: "Computers",
      price: 4599,
      rating: 4.8,
      stock: "In Stock",
      image:  "https://images.unsplash.com/photo-1511467687858-23d96c32e4ae",
    },
  ];

  const filteredProducts = products.filter((item) =>
    item.name.toLowerCase().includes(search.toLowerCase())
  );

  return (
    <div className="space-y-8">

      {/* Header */}

      <div className="rounded-1xl bg-gradient-to-r from-blue-700 to-indigo-700 p-8 text-white shadow-xl">

        <h1 className="text-3xl font-bold">
          Products
        </h1>

        <p className="mt-2 text-blue-100">
          Discover premium products from trusted vendors.
        </p>

      </div>

      {/* Search */}

      <div className="rounded-2xl bg-white p-6 shadow-lg">

        <div className="flex flex-col gap-2 lg:flex-row lg:items-center lg:justify-between">

          <div className="relative w-full lg:w-96">

            <FaSearch className="absolute right-6 top-2 text-gray-400" />

            <input
              type="text"
              placeholder="Search products..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              className="w-full rounded-xl border py-3 pl-11 pr-4 outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-200"
            />

          </div>

          <button className="flex items-center gap-2 rounded-2xl bg-blue-600 px-8 py-1 text-white transition hover:bg-blue-700">
            <FaFilter />
            Filters
          </button>

        </div>

      </div>

      {/* Product Grid */}

      <div className="grid gap-2
       sm:grid-cols-2 xl:grid-cols-4">

        {filteredProducts.map((item) => (

          <div
            key={item.id}
            className="overflow-hidden rounded-2xl bg-white shadow-lg transition-all duration-300 hover:-translate-y-2 hover:shadow-2xl"
          >

            <img
              src={item.image}
              alt={item.name}
              className="h-56 w-full object-cover"
            />

            <div className="p-5">

              <span className="rounded-full bg-blue-100 px-3 py-1 text-xs font-semibold text-blue-700">
                {item.category}
              </span>

              <h2 className="mt-4 text-xl font-bold text-gray-800">
                {item.name}
              </h2>

              <div className="mt-3 flex items-center gap-2">

                <FaStar className="text-yellow-400" />

                <span className="font-semibold">
                  {item.rating}
                </span>

              </div>

              <div className="mt-4 flex items-center justify-between">

                <h3 className="text-2xl font-bold text-blue-600">
                  ₹{item.price.toLocaleString()}
                </h3>

                <span
                  className={`rounded-full px-3 py-1 text-xs font-semibold ${
                    item.stock === "In Stock"
                      ? "bg-green-100 text-green-700"
                      : "bg-yellow-100 text-yellow-700"
                  }`}
                >
                  {item.stock}
                </span>

              </div>

              <button className="mt-6 flex w-full items-center justify-center gap-2 rounded-xl bg-blue-600 py-3 font-semibold text-white transition hover:bg-blue-700">
                <FaShoppingCart />
                Add to Cart
              </button>

            </div>

          </div>

        ))}

      </div>

    </div>
  );
};

export default Products;