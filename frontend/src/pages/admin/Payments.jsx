import { useState } from "react";
import {
  FaSearch,
  FaWallet,
  FaMoneyBillWave,
  FaUniversity,
  FaCheckCircle,
  FaClock,
  FaEye,
  FaDownload,
  FaTrash,
} from "react-icons/fa";

const Payments = () => {
  const [search, setSearch] = useState("");

  const payments = [
    {
      id: "#PAY1001",
      customer: "Rahul",
      vendor: "Tech World",
      amount: "₹78,999",
      method: "UPI",
      date: "05 Jul 2026",
      status: "Completed",
    },
    {
      id: "#PAY1002",
      customer: "Priya",
      vendor: "Fashion Hub",
      amount: "₹4,599",
      method: "Credit Card",
      date: "04 Jul 2026",
      status: "Completed",
    },
    {
      id: "#PAY1003",
      customer: "Karthick",
      vendor: "Digital Store",
      amount: "₹8,999",
      method: "Net Banking",
      date: "03 Jul 2026",
      status: "Pending",
    },
    {
      id: "#PAY1004",
      customer: "Arun",
      vendor: "Furniture Hub",
      amount: "₹12,999",
      method: "Debit Card",
      date: "02 Jul 2026",
      status: "Completed",
    },
    {
      id: "#PAY1005",
      customer: "Sanjay",
      vendor: "Smart Store",
      amount: "₹5,499",
      method: "Wallet",
      date: "01 Jul 2026",
      status: "Pending",
    },
  ];

  const filteredPayments = payments.filter((payment) =>
    Object.values(payment)
      .join(" ")
      .toLowerCase()
      .includes(search.toLowerCase())
  );

  return (
    <div className="space-y-8">

      {/* Header */}

      <div className="rounded-3xl bg-gradient-to-r from-emerald-700 via-green-700 to-teal-700 p-8 text-white shadow-xl">

        <div className="flex flex-col gap-5 lg:flex-row lg:items-center lg:justify-between">

          <div>

            <h1 className="text-4xl font-bold">
              Payments Management
            </h1>

            <p className="mt-2 text-green-100">
              Track all marketplace transactions and settlements.
            </p>

          </div>

          <button className="rounded-xl bg-white px-6 py-3 font-semibold text-green-700 transition hover:scale-105">

            Export Payments

          </button>

        </div>

      </div>

      {/* KPI Cards */}

      <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-4">

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex justify-between">

            <div>

              <p className="text-gray-500">
                Total Revenue
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                ₹4.82 Cr
              </h2>

            </div>

            <div className="rounded-xl bg-green-600 p-4 text-white">

              <FaWallet size={24} />

            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex justify-between">

            <div>

              <p className="text-gray-500">
                Vendor Payout
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                ₹3.68 Cr
              </h2>

            </div>

            <div className="rounded-xl bg-blue-600 p-4 text-white">

              <FaUniversity size={24} />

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
                ₹42,500
              </h2>

            </div>

            <div className="rounded-xl bg-orange-500 p-4 text-white">

              <FaClock size={24} />

            </div>

          </div>

        </div>

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <div className="flex justify-between">

            <div>

              <p className="text-gray-500">
                Successful
              </p>

              <h2 className="mt-2 text-3xl font-bold">
                98.8%
              </h2>

            </div>

            <div className="rounded-xl bg-purple-600 p-4 text-white">

              <FaCheckCircle size={24} />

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
            placeholder="Search payment..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="w-full rounded-xl border py-3 pl-12 pr-4 outline-none focus:border-green-500 focus:ring-2 focus:ring-green-200"
          />

        </div>

      </div>

      {/* Table */}

      <div className="overflow-hidden rounded-2xl bg-white shadow-lg">

        <div className="overflow-x-auto">

          <table className="min-w-full">

            <thead className="bg-slate-100">

              <tr>

                <th className="px-6 py-4 text-left">Payment ID</th>
                <th className="px-6 py-4 text-left">Customer</th>
                <th className="px-6 py-4 text-left">Vendor</th>
                <th className="px-6 py-4 text-left">Amount</th>
                <th className="px-6 py-4 text-left">Method</th>
                <th className="px-6 py-4 text-left">Date</th>
                <th className="px-6 py-4 text-left">Status</th>
                <th className="px-6 py-4 text-center">Actions</th>

              </tr>

            </thead>

            <tbody>

              {filteredPayments.map((payment) => (

                <tr
                  key={payment.id}
                  className="border-b hover:bg-green-50 transition"
                >

                  <td className="px-6 py-5 font-semibold">

                    {payment.id}

                  </td>

                  <td className="px-6">

                    {payment.customer}

                  </td>

                  <td className="px-6">

                    {payment.vendor}

                  </td>

                  <td className="px-6 font-bold text-green-600">

                    {payment.amount}

                  </td>

                  <td className="px-6">

                    {payment.method}

                  </td>

                  <td className="px-6">

                    {payment.date}

                  </td>

                  <td className="px-6">

                    <span
                      className={`rounded-full px-3 py-1 text-sm font-semibold ${
                        payment.status === "Completed"
                          ? "bg-green-100 text-green-700"
                          : "bg-yellow-100 text-yellow-700"
                      }`}
                    >
                      {payment.status}
                    </span>

                  </td>

                  <td className="px-6">

                    <div className="flex justify-center gap-2">

                      <button className="rounded-lg bg-blue-600 p-2 text-white hover:bg-blue-700">

                        <FaEye />

                      </button>

                      <button className="rounded-lg bg-green-600 p-2 text-white hover:bg-green-700">

                        <FaDownload />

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

export default Payments;