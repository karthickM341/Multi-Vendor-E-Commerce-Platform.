import { useState } from "react";
import {
  FaSearch,
  FaStar,
  FaEye,
  FaTrash,
  FaCheckCircle,
  FaCommentDots,
} from "react-icons/fa";

const Reviews = () => {
  const [search, setSearch] = useState("");

  const reviews = [
    {
      id: 1,
      customer: "Rithick",
      product: "Gaming Laptop",
      vendor: "Tech World",
      rating: 5,
      review: "Excellent product with amazing performance.",
      date: "03 Jul 2026",
      status: "Published",
    },
    {
      id: 2,
      customer: "Rahul",
      product: "Wireless Headphones",
      vendor: "Digital Store",
      rating: 4,
      review: "Very good sound quality and battery backup.",
      date: "02 Jul 2026",
      status: "Published",
    },
    {
      id: 3,
      customer: "Priya",
      product: "Smart Watch",
      vendor: "Smart Hub",
      rating: 3,
      review: "Average experience. Battery could be better.",
      date: "01 Jul 2026",
      status: "Pending",
    },
    {
      id: 4,
      customer: "Kumar",
      product: "Office Chair",
      vendor: "Furniture Zone",
      rating: 5,
      review: "Very comfortable and premium quality.",
      date: "30 Jun 2026",
      status: "Published",
    },
    {
      id: 5,
      customer: "Anitha",
      product: "DSLR Camera",
      vendor: "Camera World",
      rating: 4,
      review: "Image quality is excellent.",
      date: "28 Jun 2026",
      status: "Pending",
    },
  ];

  const filteredReviews = reviews.filter((item) =>
    Object.values(item)
      .join(" ")
      .toLowerCase()
      .includes(search.toLowerCase())
  );

  return (
    <div className="space-y-8">

      {/* Header */}

      <div className="rounded-3xl bg-gradient-to-r from-pink-600 via-rose-600 to-red-600 p-8 text-white shadow-xl">

        <div className="flex flex-col gap-4 lg:flex-row lg:items-center lg:justify-between">

          <div>
            <h1 className="text-4xl font-bold">
              Customer Reviews
            </h1>

            <p className="mt-2 text-pink-100">
              Monitor customer feedback and ratings across all vendors.
            </p>
          </div>

          <button className="rounded-xl bg-white px-6 py-3 font-semibold text-red-600 hover:scale-105 transition">
            Export Reviews
          </button>

        </div>

      </div>

      {/* Statistics */}

      <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-4">

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex items-center justify-between">

            <div>
              <p className="text-gray-500">
                Total Reviews
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                8,540
              </h2>
            </div>

            <div className="rounded-xl bg-blue-600 p-4 text-white">
              <FaCommentDots size={24} />
            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex items-center justify-between">

            <div>
              <p className="text-gray-500">
                Average Rating
              </p>

              <h2 className="mt-2 text-3xl font-bold text-yellow-500">
                4.8 ★
              </h2>
            </div>

            <div className="rounded-xl bg-yellow-500 p-4 text-white">
              <FaStar size={24} />
            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex items-center justify-between">

            <div>
              <p className="text-gray-500">
                Published
              </p>

              <h2 className="mt-2 text-3xl font-bold text-green-600">
                8,120
              </h2>
            </div>

            <div className="rounded-xl bg-green-600 p-4 text-white">
              <FaCheckCircle size={24} />
            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex items-center justify-between">

            <div>
              <p className="text-gray-500">
                Pending
              </p>

              <h2 className="mt-2 text-3xl font-bold text-orange-600">
                420
              </h2>
            </div>

            <div className="rounded-xl bg-orange-500 p-4 text-white">
              <FaCommentDots size={24} />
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
            placeholder="Search reviews..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="w-full rounded-xl border py-3 pl-12 pr-4 outline-none focus:border-red-500 focus:ring-2 focus:ring-red-200"
          />

        </div>

      </div>

      {/* Reviews Table */}

      <div className="overflow-hidden rounded-2xl bg-white shadow-lg">

        <div className="overflow-x-auto">

          <table className="min-w-full">

            <thead className="bg-slate-100">

              <tr>
                <th className="px-6 py-4 text-left">Customer</th>
                <th className="px-6 py-4 text-left">Product</th>
                <th className="px-6 py-4 text-left">Vendor</th>
                <th className="px-6 py-4 text-left">Rating</th>
                <th className="px-6 py-4 text-left">Review</th>
                <th className="px-6 py-4 text-left">Date</th>
                <th className="px-6 py-4 text-left">Status</th>
                <th className="px-6 py-4 text-center">Actions</th>
              </tr>

            </thead>

            <tbody>

              {filteredReviews.map((item) => (

                <tr
                  key={item.id}
                  className="border-b hover:bg-red-50 transition"
                >

                  <td className="px-6 py-5 font-semibold">
                    {item.customer}
                  </td>

                  <td className="px-6">
                    {item.product}
                  </td>

                  <td className="px-6">
                    {item.vendor}
                  </td>

                  <td className="px-6">

                    <span className="flex items-center gap-1 text-yellow-500">

                      <FaStar />

                      {item.rating}

                    </span>

                  </td>

                  <td className="max-w-xs px-6">
                    {item.review}
                  </td>

                  <td className="px-6">
                    {item.date}
                  </td>

                  <td className="px-6">

                    <span
                      className={`rounded-full px-3 py-1 text-sm font-semibold ${
                        item.status === "Published"
                          ? "bg-green-100 text-green-700"
                          : "bg-yellow-100 text-yellow-700"
                      }`}
                    >
                      {item.status}
                    </span>

                  </td>

                  <td className="px-6">

                    <div className="flex justify-center gap-2">

                      <button className="rounded-lg bg-blue-600 p-2 text-white hover:bg-blue-700">
                        <FaEye />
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

export default Reviews;