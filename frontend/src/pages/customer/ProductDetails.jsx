import Card from "../../components/ui/Card";
import Button from "../../components/ui/Button";

const ProductDetails = () => {
  const product = {
    name: "Laptop",
    category: "Electronics",
    price: "₹65,000",
    stock: 12,
    description:
      "High-performance laptop suitable for work, study, and entertainment.",
  };

  return (
    <Card>
      <div className="grid gap-8 md:grid-cols-2">

        {/* Product Image */}
        <div className="flex items-center justify-center rounded-lg bg-gray-100 p-10">
          <span className="text-gray-400">
            Product Image
          </span>
        </div>

        {/* Product Details */}
        <div className="space-y-4">
          <h2 className="text-3xl font-bold text-gray-800">
            {product.name}
          </h2>

          <p className="text-gray-500">
            Category: {product.category}
          </p>

          <p className="text-2xl font-semibold text-blue-600">
            {product.price}
          </p>

          <p className="text-green-600 font-medium">
            In Stock: {product.stock}
          </p>

          <p className="text-gray-600">
            {product.description}
          </p>

          <Button className="w-auto">
            Add to Cart
          </Button>
        </div>

      </div>
    </Card>
  );
};

export default ProductDetails;