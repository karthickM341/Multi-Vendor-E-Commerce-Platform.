import {
  FaBoxOpen,
  FaShoppingBag,
  FaRupeeSign,
  FaExclamationTriangle,
  FaPlusCircle,
  FaEye,
  FaTruck,
  FaChartLine,
} from "react-icons/fa";

const Dashboard = () => {
  const stats = [
    {
      title: "Total Products",
      value: "148",
      icon: <FaBoxOpen size={28} />,
      color: "bg-blue-500",
    },
    {
      title: "Orders",
      value: "324",
      icon: <FaShoppingBag size={28} />,
      color: "bg-green-500",
    },
    {
      title: "Revenue",
      value: "₹4,82,500",
      icon: <FaRupeeSign size={28} />,
      color: "bg-purple-500",
    },
    {
      title: "Low Stock",
      value: "12",
      icon: <FaExclamationTriangle size={28} />,
      color: "bg-red-500",
    },
  ];

  const orders = [
    {
      id: "#ORD1024",
      customer: "Rahul",
      product: "Gaming Laptop",
      amount: "₹78,999",
      status: "Delivered",
    },
    {
      id: "#ORD1025",
      customer: "Karthik",
      product: "Smart Watch",
      amount: "₹5,999",
      status: "Pending",
    },
    {
      id: "#ORD1026",
      customer: "Arun",
      product: "Headphones",
      amount: "₹3,499",
      status: "Shipped",
    },
    {
      id: "#ORD1027",
      customer: "Priya",
      product: "Bluetooth Speaker",
      amount: "₹2,999",
      status: "Delivered",
    },
  ];

  const lowStock = [
    {
      name: "Wireless Mouse",
      stock: 5,
    },
    {
      name: "Gaming Keyboard",
      stock: 3,
    },
    {
      name: "Power Bank",
      stock: 7,
    },
    {
      name: "USB Hub",
      stock: 2,
    },
  ];

  return (
    <div className="space-y-8">

      {/* Banner */}

      <div className="rounded-3xl bg-gradient-to-r from-blue-700 via-blue-600 to-indigo-700 p-8 text-white shadow-xl">

        <div className="flex flex-col gap-6 md:flex-row md:items-center md:justify-between">

          <div>

            <h1 className="text-4xl font-bold">
              Vendor Dashboard
            </h1>

            <p className="mt-3 text-blue-100">
              Manage your products, orders and earnings from one place.
            </p>

          </div>

          <button className="rounded-xl bg-white px-6 py-3 font-semibold text-blue-700 transition hover:scale-105">
            + Add Product
          </button>

        </div>

      </div>

      {/* KPI */}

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

      {/* Sales + Quick Actions */}

      <div className="grid gap-6 lg:grid-cols-3">

        {/* Sales */}

        <div className="lg:col-span-2 rounded-2xl bg-white p-6 shadow-lg">

          <div className="mb-6 flex items-center justify-between">

            <h2 className="text-xl font-bold">
              Monthly Sales
            </h2>

            <FaChartLine className="text-blue-600" />

          </div>

          <div className="space-y-6">

            <div>

              <div className="mb-2 flex justify-between">

                <span>Sales Target</span>

                <span>78%</span>

              </div>

              <div className="h-4 rounded-full bg-gray-200">

                <div className="h-4 w-[78%] rounded-full bg-blue-600"></div>

              </div>

            </div>

            <div>

              <div className="mb-2 flex justify-between">

                <span>Order Completion</span>

                <span>92%</span>

              </div>

              <div className="h-4 rounded-full bg-gray-200">

                <div className="h-4 w-[92%] rounded-full bg-green-500"></div>

              </div>

            </div>

            <div>

              <div className="mb-2 flex justify-between">

                <span>Customer Satisfaction</span>

                <span>96%</span>

              </div>

              <div className="h-4 rounded-full bg-gray-200">

                <div className="h-4 w-[96%] rounded-full bg-purple-600"></div>

              </div>

            </div>

          </div>

        </div>

        {/* Quick Actions */}

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <h2 className="mb-6 text-xl font-bold">
            Quick Actions
          </h2>

          <div className="space-y-4">

            <button className="flex w-full items-center gap-3 rounded-xl bg-blue-600 p-4 text-white hover:bg-blue-700">
              <FaPlusCircle />
              Add Product
            </button>

            <button className="flex w-full items-center gap-3 rounded-xl bg-green-600 p-4 text-white hover:bg-green-700">
              <FaEye />
              View Products
            </button>

            <button className="flex w-full items-center gap-3 rounded-xl bg-orange-500 p-4 text-white hover:bg-orange-600">
              <FaTruck />
              Manage Orders
            </button>

          </div>

        </div>

      </div>

      {/* Tables */}

      <div className="grid gap-6 lg:grid-cols-3">

        {/* Orders */}

        <div className="lg:col-span-2 rounded-2xl bg-white p-6 shadow-lg">

          <h2 className="mb-5 text-xl font-bold">
            Recent Orders
          </h2>

          <div className="overflow-x-auto">

            <table className="w-full">

              <thead>

                <tr className="border-b">

                  <th className="py-3 text-left">Order</th>
                  <th className="text-left">Customer</th>
                  <th className="text-left">Product</th>
                  <th className="text-left">Amount</th>
                  <th className="text-left">Status</th>

                </tr>

              </thead>

              <tbody>

                {orders.map((order) => (

                  <tr
                    key={order.id}
                    className="border-b hover:bg-gray-50"
                  >

                    <td className="py-4">
                      {order.id}
                    </td>

                    <td>{order.customer}</td>

                    <td>{order.product}</td>

                    <td>{order.amount}</td>

                    <td>

                      <span className="rounded-full bg-green-100 px-3 py-1 text-sm text-green-700">
                        {order.status}
                      </span>

                    </td>

                  </tr>

                ))}

              </tbody>

            </table>

          </div>

        </div>

        {/* Low Stock */}

        <div className="rounded-2xl bg-white p-6 shadow-lg">

          <h2 className="mb-5 text-xl font-bold">
            Low Stock Alerts
          </h2>

          <div className="space-y-4">

            {lowStock.map((item) => (

              <div
                key={item.name}
                className="flex items-center justify-between rounded-xl border p-4 hover:bg-red-50"
              >

                <div>

                  <h3 className="font-semibold">
                    {item.name}
                  </h3>

                  <p className="text-sm text-gray-500">
                    Only {item.stock} left
                  </p>

                </div>

                <span className="rounded-full bg-red-100 px-3 py-1 text-red-600">
                  Low
                </span>

              </div>

            ))}

          </div>

        </div>

      </div>

    </div>
  );
};

export default Dashboard;