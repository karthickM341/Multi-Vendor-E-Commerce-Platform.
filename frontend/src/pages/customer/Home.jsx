import {
  FaShoppingBag,
  FaShoppingCart,
  FaBoxOpen,
  FaUserCircle,
  FaArrowRight,
} from "react-icons/fa";

const Home = () => {
  const stats = [
    {
      title: "Products",
      value: "250+",
      color: "bg-blue-500",
      icon: <FaBoxOpen />,
    },
    {
      title: "Orders",
      value: "18",
      color: "bg-green-500",
      icon: <FaShoppingBag />,
    },
    {
      title: "Cart Items",
      value: "5",
      color: "bg-orange-500",
      icon: <FaShoppingCart />,
    },
    {
      title: "Profile",
      value: "100%",
      color: "bg-purple-500",
      icon: <FaUserCircle />,
    },
  ];

  const categories = [
    "Electronics",
    "Fashion",
    "Groceries",
    "Mobiles",
    "Computers",
    "Sports",
    "Furniture",
    "Accessories",
  ];

  const products = [
    {
      name: "Gaming Laptop",
      price: "₹78,999",
      image: "https://images.unsplash.com/photo-1496181133206-80ce9b88a853",
    },
    {
      name: "Wireless Headphones",
      price: "₹3,499",
      image:  "https://images.unsplash.com/photo-1505740420928-5e560c06d30e",
    },
    {
      name: "Smart Watch",
      price: "₹5,999",
      image: "https://images.unsplash.com/photo-1546868871-7041f2a55e12",
    },
    {
      name: "DSLR Camera",
      price: "₹62,500",
      image:  "https://images.unsplash.com/photo-1516035069371-29a1b244cc32",
    },
  ];

  const orders = [
    {
      id: "#10245",
      status: "Delivered",
      amount: "₹5,200",
    },
    {
      id: "#10246",
      status: "Shipping",
      amount: "₹2,100",
    },
    {
      id: "#10247",
      status: "Pending",
      amount: "₹8,450",
    },
  ];

  return (
    <div className="space-y-8">

      {/* Hero Banner */}

      <div className="rounded-2xl bg-gradient-to-r from-blue-700 to-indigo-700 p-10 text-white shadow-xl">

        <h1 className="text-3xl font-bold">
          Welcome Back 
        </h1>

        <p className="mt-3 max-w-2xl text-blue-100">
          Discover premium products from trusted vendors,
          track your orders and enjoy a seamless shopping
          experience.
        </p>

        <button className="mt-8 flex items-center gap-2 rounded-xl bg-white px-6 py-3 font-semibold text-blue-700 transition hover:scale-105">
          Shop Now
          <FaArrowRight />
        </button>

      </div>

      {/* Statistics */}

      <div className="grid gap-3 sm:grid-cols-2 xl:grid-cols-4">

        {stats.map((item) => (

          <div
            key={item.title}
            className="rounded-2xl bg-white p-6 shadow-lg transition hover:-translate-y-1 hover:shadow-xl"
          >

            <div
              className={`mb-5 flex h-14 w-14 items-center justify-center rounded-xl text-2xl text-white ${item.color}`}
            >
              {item.icon}
            </div>

            <p className="text-gray-500">
              {item.title}
            </p>

            <h2 className="mt-2 text-3xl font-bold">
              {item.value}
            </h2>

          </div>

        ))}

      </div>

      {/* Categories */}

      <div className="rounded-2xl bg-white p-6 shadow-lg">

        <div className="mb-6 flex items-center justify-between">

          <h2 className="text-2xl font-bold">
            Shop by Category
          </h2>

          <button className="text-blue-600 font-semibold">
            View All
          </button>

        </div>

        <div className="grid gap-3 sm:grid-cols-2 md:grid-cols-4">

          {categories.map((item) => (

            <div
              key={item}
              className="cursor-pointer rounded-xl border p-5 text-center transition hover:border-blue-600 hover:bg-blue-50 hover:shadow-md"
            >
              <div className="mb-3 text-4xl">📦</div>

              <p className="font-semibold">
                {item}
              </p>

            </div>

          ))}

        </div>

      </div>

      {/* Featured Products */}

      <div className="rounded-2xl bg-white p-6 shadow-lg">

        <div className="mb-6 flex items-center justify-between">

          <h2 className="text-2xl font-bold">
            Featured Products
          </h2>

          <button className="text-blue-600 font-semibold">
            View All
          </button>

        </div>

        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">

          {products.map((item) => (

            <div
              key={item.name}
              className="overflow-hidden rounded-2xl border transition hover:-translate-y-1 hover:shadow-xl"
            >

              <img
                src={item.image}
                alt={item.name}
                className="h-48 w-full object-cover"
              />

              <div className="p-5">

                <h3 className="font-bold">
                  {item.name}
                </h3>

                <p className="mt-2 text-lg font-bold text-blue-600">
                  {item.price}
                </p>

                <button className="mt-5 w-full rounded-xl bg-blue-600 py-3 font-semibold text-white transition hover:bg-blue-700">
                  Add to Cart
                </button>

              </div>

            </div>

          ))}

        </div>

      </div>

      {/* Recent Orders */}

      <div className="rounded-2xl bg-white p-6 shadow-lg">

        <h2 className="mb-6 text-2xl font-bold">
          Recent Orders
        </h2>

        <div className="space-y-4">

          {orders.map((order) => (

            <div
              key={order.id}
              className="flex items-center justify-between rounded-xl border p-5 transition hover:bg-gray-50"
            >

              <div>

                <h4 className="font-bold">
                  {order.id}
                </h4>

                <p className="text-sm text-gray-500">
                  Order Status
                </p>

              </div>

              <span
                className={`rounded-full px-4 py-2 text-sm font-semibold ${
                  order.status === "Delivered"
                    ? "bg-green-100 text-green-700"
                    : order.status === "Shipping"
                    ? "bg-blue-100 text-blue-700"
                    : "bg-yellow-100 text-yellow-700"
                }`}
              >
                {order.status}
              </span>

              <h3 className="font-bold text-blue-600">
                {order.amount}
              </h3>

            </div>

          ))}

        </div>

      </div>

    </div>
  );
};

export default Home;