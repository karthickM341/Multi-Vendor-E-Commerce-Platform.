import {
  FaUserCircle,
  FaEnvelope,
  FaPhone,
  FaMapMarkerAlt,
  FaEdit,
  FaLock,
  FaShoppingBag,
  FaHeart,
  FaShoppingCart,
  FaStar,
} from "react-icons/fa";

const Profile = () => {
  const user = {
    fullName: "Karthick",
    email: "karthick0987@gmail.com",
    phone: "+91 9876543210",
    address: "Coimbatore, Tamil Nadu",
    role: "Customer",
  };

  const stats = [
    {
      title: "Orders",
      value: "18",
      color: "bg-blue-500",
      icon: <FaShoppingBag />,
    },
    {
      title: "Wishlist",
      value: "12",
      color: "bg-red-500",
      icon: <FaHeart />,
    },
    {
      title: "Cart",
      value: "5",
      color: "bg-green-500",
      icon: <FaShoppingCart />,
    },
    {
      title: "Reviews",
      value: "24",
      color: "bg-yellow-500",
      icon: <FaStar />,
    },
  ];

  return (
    <div className="space-y-8">

      {/* Hero */}

      <div className="rounded-2xl bg-gradient-to-r from-blue-700 to-indigo-700 p-8 text-white shadow-xl">

        <h1 className="text-4xl font-bold">
          My Profile
        </h1>

        <p className="mt-2 text-blue-100">
          Manage your personal information and account settings.
        </p>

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

      {/* Profile Details */}

      <div className="grid gap-3 lg:grid-cols-3">

        {/* Left */}

        <div className="rounded-2xl bg-white p-8 text-center shadow-lg">

          <FaUserCircle className="mx-auto text-8xl text-blue-600" />

          <h2 className="mt-5 text-2xl font-bold">
            {user.fullName}
          </h2>

          <p className="mt-2 text-gray-500">
            {user.role}
          </p>

          <button className="mt-8 w-full rounded-xl bg-blue-600 py-3 font-semibold text-white transition hover:bg-blue-700">
            <FaEdit className="mr-2 inline" />
            Edit Profile
          </button>

          <button className="mt-4 w-full rounded-xl border border-gray-300 py-3 font-semibold transition hover:bg-gray-100">
            <FaLock className="mr-2 inline" />
            Change Password
          </button>

        </div>

        {/* Right */}

        <div className="lg:col-span-2 rounded-2xl bg-white p-8 shadow-lg">

          <h2 className="mb-8 text-2xl font-bold">
            Personal Information
          </h2>

          <div className="grid gap-6 md:grid-cols-2">

            <div className="rounded-xl border p-5">

              <div className="mb-3 flex items-center gap-3">

                <FaUserCircle className="text-blue-600" />

                <h4 className="font-semibold">
                  Full Name
                </h4>

              </div>

              <p>{user.fullName}</p>

            </div>

            <div className="rounded-xl border p-5">

              <div className="mb-3 flex items-center gap-3">

                <FaEnvelope className="text-blue-600" />

                <h4 className="font-semibold">
                  Email
                </h4>

              </div>

              <p>{user.email}</p>

            </div>

            <div className="rounded-xl border p-5">

              <div className="mb-3 flex items-center gap-3">

                <FaPhone className="text-blue-600" />

                <h4 className="font-semibold">
                  Phone
                </h4>

              </div>

              <p>{user.phone}</p>

            </div>

            <div className="rounded-xl border p-5">

              <div className="mb-3 flex items-center gap-3">

                <FaMapMarkerAlt className="text-blue-600" />

                <h4 className="font-semibold">
                  Address
                </h4>

              </div>

              <p>{user.address}</p>

            </div>

          </div>

          {/* Address */}

          <div className="mt-10 rounded-2xl bg-gray-50 p-6">

            <h3 className="mb-4 text-xl font-bold">
              Default Delivery Address
            </h3>

            <p className="text-gray-600">
              12, Avinashi Road,
            </p>

            <p className="text-gray-600">
              Coimbatore,
            </p>

            <p className="text-gray-600">
              Tamil Nadu - 641001
            </p>

            <button className="mt-5 rounded-xl bg-blue-600 px-6 py-3 font-semibold text-white transition hover:bg-blue-700">
              Update Address
            </button>

          </div>

        </div>

      </div>

    </div>
  );
};

export default Profile;