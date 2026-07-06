import {
  FaWallet,
  FaMoneyBillWave,
  FaUniversity,
  FaChartLine,
  FaArrowUp,
  FaCheckCircle,
  FaClock,
} from "react-icons/fa";

const Payments = () => {
  const stats = [
    {
      title: "Total Earnings",
      value: "₹8,45,600",
      icon: <FaWallet size={28} />,
      color: "bg-blue-500",
    },
    {
      title: "Available Balance",
      value: "₹1,82,500",
      icon: <FaMoneyBillWave size={28} />,
      color: "bg-green-500",
    },
    {
      title: "Withdrawn",
      value: "₹6,63,100",
      icon: <FaUniversity size={28} />,
      color: "bg-purple-500",
    },
    {
      title: "This Month",
      value: "₹92,300",
      icon: <FaChartLine size={28} />,
      color: "bg-orange-500",
    },
  ];

  const transactions = [
    {
      id: "#PAY1001",
      date: "01 Jul 2026",
      order: "#ORD1024",
      amount: "₹78,999",
      status: "Completed",
    },
    {
      id: "#PAY1002",
      date: "03 Jul 2026",
      order: "#ORD1025",
      amount: "₹5,999",
      status: "Pending",
    },
    {
      id: "#PAY1003",
      date: "05 Jul 2026",
      order: "#ORD1026",
      amount: "₹3,499",
      status: "Completed",
    },
    {
      id: "#PAY1004",
      date: "06 Jul 2026",
      order: "#ORD1027",
      amount: "₹8,999",
      status: "Completed",
    },
  ];

  return (
    <div className="space-y-8">

      {/* Header */}

      <div className="rounded-3xl bg-gradient-to-r from-green-600 to-emerald-700 p-8 text-white shadow-xl">

        <div className="flex flex-col gap-5 lg:flex-row lg:items-center lg:justify-between">

          <div>

            <h1 className="text-4xl font-bold">
              Payments
            </h1>

            <p className="mt-2 text-green-100">
              Monitor your earnings and payment history.
            </p>

          </div>

          <button className="rounded-xl bg-white px-6 py-3 font-semibold text-green-700 transition hover:scale-105">

            Withdraw Funds

          </button>

        </div>

      </div>

      {/* Statistics */}

      <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-4">

        {stats.map((item) => (

          <div
            key={item.title}
            className="rounded-2xl bg-white p-6 shadow-lg transition hover:-translate-y-2 hover:shadow-2xl"
          >

            <div className="flex items-center justify-between">

              <div>

                <p className="text-gray-500">
                  {item.title}
                </p>

                <h2 className="mt-2 text-3xl font-bold">
                  {item.value}
                </h2>

              </div>

              <div
                className={`${item.color} rounded-xl p-4 text-white`}
              >
                {item.icon}
              </div>

            </div>

          </div>

        ))}

      </div>

      {/* Earnings */}

      <div className="grid gap-6 lg:grid-cols-3">

        <div className="lg:col-span-2 rounded-2xl bg-white p-6 shadow-lg">

          <h2 className="mb-6 text-xl font-bold">
            Earnings Progress
          </h2>

          <div className="space-y-6">

            <div>

              <div className="mb-2 flex justify-between">

                <span>Monthly Target</span>

                <span>82%</span>

              </div>

              <div className="h-4 rounded-full bg-gray-200">

                <div className="h-4 w-[82%] rounded-full bg-green-600"></div>

              </div>

            </div>

            <div>

              <div className="mb-2 flex justify-between">

                <span>Withdrawal Limit</span>

                <span>65%</span>

              </div>

              <div className="h-4 rounded-full bg-gray-200">

                <div className="h-4 w-[65%] rounded-full bg-blue-600"></div>

              </div>

            </div>

          </div>

        </div>

        {/* Withdraw */}

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <h2 className="mb-5 text-xl font-bold">
            Quick Withdraw
          </h2>

          <p className="text-gray-500">
            Available Balance
          </p>

          <h2 className="mt-3 text-4xl font-bold text-green-600">
            ₹1,82,500
          </h2>

          <button className="mt-8 flex w-full items-center justify-center gap-2 rounded-xl bg-green-600 py-3 font-semibold text-white transition hover:bg-green-700">

            <FaArrowUp />

            Withdraw Now

          </button>

        </div>

      </div>

      {/* Transactions */}

      <div className="rounded-2xl bg-white p-6 shadow-lg">

        <h2 className="mb-6 text-2xl font-bold">
          Payment History
        </h2>

        <div className="overflow-x-auto">

          <table className="w-full">

            <thead>

              <tr className="border-b">

                <th className="py-3 text-left">
                  Payment ID
                </th>

                <th className="text-left">
                  Date
                </th>

                <th className="text-left">
                  Order
                </th>

                <th className="text-left">
                  Amount
                </th>

                <th className="text-left">
                  Status
                </th>

              </tr>

            </thead>

            <tbody>

              {transactions.map((payment) => (

                <tr
                  key={payment.id}
                  className="border-b hover:bg-gray-50"
                >

                  <td className="py-4">
                    {payment.id}
                  </td>

                  <td>
                    {payment.date}
                  </td>

                  <td>
                    {payment.order}
                  </td>

                  <td className="font-semibold">
                    {payment.amount}
                  </td>

                  <td>

                    <span
                      className={`inline-flex items-center gap-2 rounded-full px-3 py-1 text-sm font-medium ${
                        payment.status === "Completed"
                          ? "bg-green-100 text-green-700"
                          : "bg-yellow-100 text-yellow-700"
                      }`}
                    >

                      {payment.status === "Completed" ? (
                        <FaCheckCircle />
                      ) : (
                        <FaClock />
                      )}

                      {payment.status}

                    </span>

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