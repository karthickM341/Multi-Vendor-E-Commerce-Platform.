import {
  FaUsers,
  FaStore,
  FaBoxOpen,
  FaShoppingCart,
  FaMoneyBillWave,
  FaChartLine,
  FaArrowUp,
  FaCheckCircle,
  FaClock,
} from "react-icons/fa";

const Dashboard = () => {
  const stats = [
    {
      title: "Users",
      value: "12,548",
      icon: <FaUsers size={28} />,
      color: "bg-blue-600",
    },
    {
      title: "Vendors",
      value: "248",
      icon: <FaStore size={28} />,
      color: "bg-purple-600",
    },
    {
      title: "Products",
      value: "8,932",
      icon: <FaBoxOpen size={28} />,
      color: "bg-green-600",
    },
    {
      title: "Orders",
      value: "15,682",
      icon: <FaShoppingCart size={28} />,
      color: "bg-orange-500",
    },
    {
      title: "Revenue",
      value: "₹42.6 L",
      icon: <FaMoneyBillWave size={28} />,
      color: "bg-emerald-600",
    },
    {
      title: "Growth",
      value: "+18%",
      icon: <FaChartLine size={28} />,
      color: "bg-red-500",
    },
  ];

  const activities = [
    "New vendor registration approved",
    "Customer placed 25 new orders",
    "5 products are low in stock",
    "Payment settlement completed",
    "Admin updated categories",
  ];

  const vendors = [
    {
      name: "Tech World",
      products: 324,
      sales: "₹8.5L",
    },
    {
      name: "Fashion Hub",
      products: 211,
      sales: "₹6.9L",
    },
    {
      name: "Digital Store",
      products: 176,
      sales: "₹5.2L",
    },
  ];

  const orders = [
    {
      id: "#ORD1025",
      customer: "Rahul",
      amount: "₹24,500",
      status: "Completed",
    },
    {
      id: "#ORD1026",
      customer: "Karthick",
      amount: "₹5,999",
      status: "Pending",
    },
    {
      id: "#ORD1027",
      customer: "Priya",
      amount: "₹2,499",
      status: "Completed",
    },
  ];

  return (
    <div className="space-y-8">

      {/* Banner */}

      <div className="rounded-3xl bg-gradient-to-r from-indigo-700 via-blue-700 to-cyan-600 p-8 text-white shadow-xl">

        <div className="flex flex-col gap-6 lg:flex-row lg:justify-between lg:items-center">

          <div>

            <h1 className="text-4xl font-bold">
              Admin Dashboard
            </h1>

            <p className="mt-3 text-blue-100">
              Monitor your marketplace performance, vendors, customers and revenue.
            </p>

          </div>

          <button className="rounded-xl bg-white px-6 py-3 font-semibold text-blue-700 hover:scale-105 transition">

            Generate Report

          </button>

        </div>

      </div>

      {/* KPI */}

      <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-3">

        {stats.map((item) => (

          <div
            key={item.title}
            className="rounded-2xl bg-white p-6 shadow-lg hover:shadow-2xl transition hover:-translate-y-2"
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

              <div className={`${item.color} rounded-xl p-4 text-white`}>

                {item.icon}

              </div>

            </div>

          </div>

        ))}

      </div>

      {/* Performance */}

      <div className="grid gap-6 lg:grid-cols-3">

        <div className="lg:col-span-2 rounded-2xl bg-white p-6 shadow-lg">

          <h2 className="mb-6 text-xl font-bold">
            Marketplace Performance
          </h2>

          <div className="space-y-6">

            <div>

              <div className="mb-2 flex justify-between">

                <span>Monthly Revenue</span>

                <span>84%</span>

              </div>

              <div className="h-4 rounded-full bg-gray-200">

                <div className="h-4 w-[84%] rounded-full bg-blue-600"></div>

              </div>

            </div>

            <div>

              <div className="mb-2 flex justify-between">

                <span>Vendor Growth</span>

                <span>72%</span>

              </div>

              <div className="h-4 rounded-full bg-gray-200">

                <div className="h-4 w-[72%] rounded-full bg-green-500"></div>

              </div>

            </div>

            <div>

              <div className="mb-2 flex justify-between">

                <span>Customer Satisfaction</span>

                <span>95%</span>

              </div>

              <div className="h-4 rounded-full bg-gray-200">

                <div className="h-4 w-[95%] rounded-full bg-purple-600"></div>

              </div>

            </div>

          </div>

        </div>

        {/* Quick Actions */}

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <h2 className="mb-5 text-xl font-bold">
            Quick Actions
          </h2>

          <div className="space-y-4">

            <button className="w-full rounded-xl bg-blue-600 py-3 text-white font-semibold hover:bg-blue-700">

              Manage Users

            </button>

            <button className="w-full rounded-xl bg-green-600 py-3 text-white font-semibold hover:bg-green-700">

              Approve Vendors

            </button>

            <button className="w-full rounded-xl bg-purple-600 py-3 text-white font-semibold hover:bg-purple-700">

              View Reports

            </button>

          </div>

        </div>

      </div>

      {/* Bottom */}

      <div className="grid gap-6 lg:grid-cols-3">

        {/* Activities */}

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <h2 className="mb-5 text-xl font-bold">
            Recent Activities
          </h2>

          <div className="space-y-4">

            {activities.map((activity) => (

              <div
                key={activity}
                className="flex items-center gap-3 rounded-xl border p-3 hover:bg-gray-50"
              >

                <FaArrowUp className="text-blue-600" />

                <p>{activity}</p>

              </div>

            ))}

          </div>

        </div>

        {/* Vendors */}

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <h2 className="mb-5 text-xl font-bold">
            Top Vendors
          </h2>

          <div className="space-y-5">

            {vendors.map((vendor) => (

              <div
                key={vendor.name}
                className="rounded-xl border p-4"
              >

                <h3 className="font-semibold">
                  {vendor.name}
                </h3>

                <p className="text-gray-500">
                  Products : {vendor.products}
                </p>

                <p className="font-bold text-green-600">
                  {vendor.sales}
                </p>

              </div>

            ))}

          </div>

        </div>

        {/* Orders */}

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <h2 className="mb-5 text-xl font-bold">
            Latest Orders
          </h2>

          <div className="space-y-4">

            {orders.map((order) => (

              <div
                key={order.id}
                className="rounded-xl border p-4"
              >

                <div className="flex justify-between">

                  <span className="font-semibold">
                    {order.id}
                  </span>

                  <span
                    className={`rounded-full px-3 py-1 text-xs ${
                      order.status === "Completed"
                        ? "bg-green-100 text-green-700"
                        : "bg-yellow-100 text-yellow-700"
                    }`}
                  >
                    {order.status === "Completed" ? (
                      <FaCheckCircle className="inline mr-1" />
                    ) : (
                      <FaClock className="inline mr-1" />
                    )}

                    {order.status}

                  </span>

                </div>

                <p className="mt-2 text-gray-600">
                  {order.customer}
                </p>

                <h4 className="mt-1 font-bold text-blue-600">
                  {order.amount}
                </h4>

              </div>

            ))}

          </div>

        </div>

      </div>

    </div>
  );
};

export default Dashboard;