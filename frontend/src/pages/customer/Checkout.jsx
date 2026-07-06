import { useState } from "react";

import Card from "../../components/ui/Card";
import Button from "../../components/ui/Button";

const Checkout = () => {
  const [shippingAddress, setShippingAddress] = useState("");

  const handleCheckout = (e) => {
    e.preventDefault();

    // TODO:
    // orderService.checkout({
    //   shipping_address: shippingAddress,
    // });

    console.log({
      shipping_address: shippingAddress,
    });
  };

  return (
    <Card title="Checkout">
      <form
        onSubmit={handleCheckout}
        className="space-y-5"
      >
        <div>
          <label className="mb-2 block text-sm font-medium text-gray-700">
            Shipping Address
          </label>

          <textarea
            rows={5}
            value={shippingAddress}
            onChange={(e) => setShippingAddress(e.target.value)}
            placeholder="Enter your shipping address..."
            className="w-full rounded-lg border border-gray-300 p-3 text-sm focus:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-500"
            required
          />
        </div>

        <div className="flex justify-end">
          <Button
            type="submit"
            className="w-auto"
          >
            Place Order
          </Button>
        </div>
      </form>
    </Card>
  );
};

export default Checkout;