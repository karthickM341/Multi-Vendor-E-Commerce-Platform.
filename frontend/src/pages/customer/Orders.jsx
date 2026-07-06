import {
  FaBox,
  FaTruck,
  FaCheckCircle,
  FaClock,
  FaFileInvoice,
  FaMapMarkerAlt,
} from "react-icons/fa";

const Orders = () => {
  const stats = [
    {
      title: "Total Orders",
      value: "18",
      color: "bg-blue-500",
      icon: <FaBox />,
    },
    {
      title: "Delivered",
      value: "12",
      color: "bg-green-500",
      icon: <FaCheckCircle />,
    },
    {
      title: "Shipping",
      value: "4",
      color: "bg-orange-500",
      icon: <FaTruck />,
    },
    {
      title: "Pending",
      value: "2",
      color: "bg-red-500",
      icon: <FaClock />,
    },
  ];

  const orders = [
    {
      id: "#ORD10245",
      product: "Gaming Laptop",
      amount: "₹78,999",
      vendor: "Tech World",
      date: "01 July 2026",
      status: "Delivered",
    },
    {
      id: "#ORD10246",
      product: "Wireless Headphones",
      amount: "₹3,499",
      vendor: "Audio Hub",
      date: "03 July 2026",
      status: "Shipping",
    },
    {
      id: "#ORD10247",
      product: "Smart Watch",
      amount: "₹5,999",
      vendor: "Smart Store",
      date: "04 July 2026",
      status: "Pending",
    },
  ];

  return (
    <div className="space-y-8">

      {/* Hero */}

      <div className="rounded-2xl bg-gradient-to-r from-blue-700 to-indigo-700 p-8 text-white shadow-xl">

        <h1 className="text-4xl font-bold">
          My Orders
        </h1>

        <p className="mt-2 text-blue-100">
          Track and manage all your purchases in one place.
        </p>

      </div>

      {/* Statistics */}

      <div className="grid gap-3 sm:grid-cols-2 xl:grid-cols-4">

        {stats.map((item) => (

          <div
            key={item.title}
            className="rounded-2xl bg-white p-6 shadow-lg hover:-translate-y-1 hover:shadow-xl transition"
          >

            <div
              className={`h-14 w-14 rounded-xl flex items-center justify-center text-white text-2xl mb-5 ${item.color}`}
            >
              {item.icon}
            </div>

            <p className="text-gray-500">
              {item.title}
            </p>

            <h2 className="text-3xl font-bold mt-2">
              {item.value}
            </h2>

          </div>

        ))}

      </div>

      {/* Orders */}

      <div className="space-y-6">

        {orders.map((order) => (

          <div
            key={order.id}
            className="rounded-2xl bg-white p-6 shadow-lg hover:shadow-xl transition"
          >

            <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-6">

              {/* Left */}

              <div>

                <h2 className="text-2xl font-bold">
                  {order.product}
                </h2>

                <p className="mt-2 text-gray-500">
                  Order ID : {order.id}
                </p>

                <p className="text-gray-500">
                  Vendor : {order.vendor}
                </p>

                <p className="text-gray-500">
                  Ordered : {order.date}
                </p>

                <h3 className="mt-4 text-2xl font-bold text-blue-600">
                  {order.amount}
                </h3>

              </div>

              {/* Center */}

              <div className="flex flex-col gap-4">

                <span
                  className={`rounded-full px-5 py-2 text-center font-semibold
                  ${
                    order.status === "Delivered"
                      ? "bg-green-100 text-green-700"
                      : order.status === "Shipping"
                      ? "bg-blue-100 text-blue-700"
                      : "bg-yellow-100 text-yellow-700"
                  }`}
                >
                  {order.status}
                </span>

                <div className="flex items-center gap-2 text-gray-500">

                  <FaMapMarkerAlt />

                  <span>Track Available</span>

                </div>

              </div>

              {/* Right */}

              <div className="flex flex-col gap-3">

                <button className="rounded-xl bg-blue-600 px-5 py-3 text-white hover:bg-blue-700 transition">

                  Track Order

                </button>

                <button className="rounded-xl border border-gray-300 px-5 py-3 hover:bg-gray-100 transition flex items-center justify-center gap-2">

                  <FaFileInvoice />

                  Invoice

                </button>

              </div>

            </div>

            {/* Timeline */}

            <div className="mt-8">

              <div className="flex items-center justify-between">

                <div className="flex flex-col items-center">

                  <div className="h-10 w-10 rounded-full bg-green-500 text-white flex items-center justify-center">

                    ✓

                  </div>

                  <span className="mt-2 text-sm">
                    Ordered
                  </span>

                </div>

                <div className="flex-1 h-1 bg-green-500 mx-3"></div>

                <div className="flex flex-col items-center">

                  <div className="h-10 w-10 rounded-full bg-blue-500 text-white flex items-center justify-center">

                    🚚

                  </div>

                  <span className="mt-2 text-sm">
                    Shipping
                  </span>

                </div>

                <div className="flex-1 h-1 bg-gray-300 mx-3"></div>

                <div className="flex flex-col items-center">

                  <div className="h-10 w-10 rounded-full bg-gray-300 flex items-center justify-center">

                    📦

                  </div>

                  <span className="mt-2 text-sm">
                    Delivered
                  </span>

                </div>

              </div>

            </div>

          </div>

        ))}

      </div>

    </div>
  );
};

export default Orders;