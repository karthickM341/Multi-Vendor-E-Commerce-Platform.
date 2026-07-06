import { useState } from "react";
import {
  FaPlus,
  FaMinus,
  FaTrash,
  FaTag,
  FaShoppingBag,
} from "react-icons/fa";

const Cart = () => {
  const [cartItems, setCartItems] = useState([
    {
      id: 1,
      name: "Gaming Laptop",
      price: 78999,
      qty: 1,
      image: "https://images.unsplash.com/photo-1496181133206-80ce9b88a853",
    },
    {
      id: 2,
      name: "Wireless Headphones",
      price: 3499,
      qty: 2,
      image: "https://images.unsplash.com/photo-1505740420928-5e560c06d30e",
    },
  ]);

  const increaseQty = (id) => {
    setCartItems((items) =>
      items.map((item) =>
        item.id === id
          ? { ...item, qty: item.qty + 1 }
          : item
      )
    );
  };

  const decreaseQty = (id) => {
    setCartItems((items) =>
      items.map((item) =>
        item.id === id && item.qty > 1
          ? { ...item, qty: item.qty - 1 }
          : item
      )
    );
  };

  const removeItem = (id) => {
    setCartItems((items) =>
      items.filter((item) => item.id !== id)
    );
  };

  const subtotal = cartItems.reduce(
    (sum, item) => sum + item.price * item.qty,
    0
  );

  const gst = subtotal * 0.18;
  const delivery = subtotal > 5000 ? 0 : 150;
  const total = subtotal + gst + delivery;

  return (
    <div className="space-y-8">

      {/* Header */}

      <div className="rounded-1xl bg-gradient-to-r from-blue-700 to-indigo-700 p-8 text-white shadow-xl">

        <h1 className="text-4xl font-bold">
          Shopping Cart
        </h1>

        <p className="mt-2 text-blue-100">
          Review your items before checkout.
        </p>

      </div>

      <div className="grid gap-8 xl:grid-cols-3">

        {/* Left */}

        <div className="space-y-6 xl:col-span-2">

          {cartItems.map((item) => (

            <div
              key={item.id}
              className="flex flex-col gap-5 rounded-1xl bg-white p-5 shadow-lg md:flex-row md:items-center"
            >

              <img
                src={item.image}
                alt={item.name}
                className="h-28 w-28 rounded-xl object-cover"
              />

              <div className="flex-1">

                <h2 className="text-xl font-bold">
                  {item.name}
                </h2>

                <p className="mt-2 text-lg font-semibold text-blue-600">
                  ₹{item.price.toLocaleString()}
                </p>

              </div>

              {/* Quantity */}

              <div className="flex items-center gap-3">

                <button
                  onClick={() => decreaseQty(item.id)}
                  className="rounded-lg bg-gray-200 p-2 hover:bg-gray-300"
                >
                  <FaMinus />
                </button>

                <span className="w-8 text-center font-bold">
                  {item.qty}
                </span>

                <button
                  onClick={() => increaseQty(item.id)}
                  className="rounded-lg bg-blue-600 p-2 text-white hover:bg-blue-700"
                >
                  <FaPlus />
                </button>

              </div>

              {/* Remove */}

              <button
                onClick={() => removeItem(item.id)}
                className="rounded-xl bg-red-500 p-3 text-white hover:bg-red-600"
              >
                <FaTrash />
              </button>

            </div>

          ))}

        </div>

        {/* Summary */}

        <div className="rounded-1xl bg-white p-6 shadow-lg">

          <h2 className="mb-6 text-2xl font-bold">
            Order Summary
          </h2>

          {/* Coupon */}

          <div className="mb-6 flex">

            <input
              type="text"
              placeholder="Coupon Code"
              className="flex-1 rounded-l-xl border px-4 py-3 outline-none"
            />

            <button className="rounded-r-xl bg-blue-600 px-5 text-white hover:bg-blue-700">
              <FaTag />
            </button>

          </div>

          <div className="space-y-4">

            <div className="flex justify-between">
              <span>Subtotal</span>
              <span>₹{subtotal.toLocaleString()}</span>
            </div>

            <div className="flex justify-between">
              <span>GST (18%)</span>
              <span>₹{gst.toFixed(0)}</span>
            </div>

            <div className="flex justify-between">
              <span>Delivery</span>
              <span>
                {delivery === 0 ? "FREE" : `₹${delivery}`}
              </span>
            </div>

            <hr />

            <div className="flex justify-between text-xl font-bold">

              <span>Total</span>

              <span className="text-blue-600">
                ₹{total.toFixed(0)}
              </span>

            </div>

          </div>

          <button className="mt-8 flex w-full items-center justify-center gap-2 rounded-xl bg-blue-600 py-4 font-semibold text-white transition hover:bg-blue-700">

            <FaShoppingBag />

            Proceed to Checkout

          </button>

        </div>

      </div>

    </div>
  );
};

export default Cart;