import { useState } from "react";
import {
  FaCloudUploadAlt,
  FaSave,
  FaUndo,
} from "react-icons/fa";

const AddProduct = () => {
  const [product, setProduct] = useState({
    name: "",
    category: "",
    brand: "",
    sku: "",
    price: "",
    discount: "",
    quantity: "",
    status: "Active",
    description: "",
  });

  const handleChange = (e) => {
    setProduct({
      ...product,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = (e) => {
    e.preventDefault();

    console.log(product);

    alert("Product Added Successfully");
  };

  return (
    <div className="space-y-8">

      {/* Header */}

      <div className="rounded-3xl bg-gradient-to-r from-blue-700 to-indigo-700 p-8 text-white shadow-xl">

        <h1 className="text-4xl font-bold">
          Add Product
        </h1>

        <p className="mt-2 text-blue-100">
          Create a new product for your store.
        </p>

      </div>

      <form
        onSubmit={handleSubmit}
        className="rounded-3xl bg-white p-8 shadow-xl"
      >

        <div className="grid gap-6 md:grid-cols-2">

          {/* Product Name */}

          <div>

            <label className="mb-2 block font-semibold">
              Product Name
            </label>

            <input
              type="text"
              name="name"
              value={product.name}
              onChange={handleChange}
              placeholder="Gaming Laptop"
              className="w-full rounded-xl border p-3 focus:border-blue-500 focus:ring-2 focus:ring-blue-200 outline-none"
            />

          </div>

          {/* Category */}

          <div>

            <label className="mb-2 block font-semibold">
              Category
            </label>

            <select
              name="category"
              value={product.category}
              onChange={handleChange}
              className="w-full rounded-xl border p-3"
            >
              <option value="">Select Category</option>
              <option>Electronics</option>
              <option>Accessories</option>
              <option>Furniture</option>
              <option>Computers</option>
            </select>

          </div>

          {/* Brand */}

          <div>

            <label className="mb-2 block font-semibold">
              Brand
            </label>

            <input
              type="text"
              name="brand"
              value={product.brand}
              onChange={handleChange}
              placeholder="Dell"
              className="w-full rounded-xl border p-3"
            />

          </div>

          {/* SKU */}

          <div>

            <label className="mb-2 block font-semibold">
              SKU
            </label>

            <input
              type="text"
              name="sku"
              value={product.sku}
              onChange={handleChange}
              placeholder="SKU12345"
              className="w-full rounded-xl border p-3"
            />

          </div>

          {/* Price */}

          <div>

            <label className="mb-2 block font-semibold">
              Price
            </label>

            <input
              type="number"
              name="price"
              value={product.price}
              onChange={handleChange}
              placeholder="78999"
              className="w-full rounded-xl border p-3"
            />

          </div>

          {/* Discount */}

          <div>

            <label className="mb-2 block font-semibold">
              Discount %
            </label>

            <input
              type="number"
              name="discount"
              value={product.discount}
              onChange={handleChange}
              placeholder="10"
              className="w-full rounded-xl border p-3"
            />

          </div>

          {/* Quantity */}

          <div>

            <label className="mb-2 block font-semibold">
              Stock Quantity
            </label>

            <input
              type="number"
              name="quantity"
              value={product.quantity}
              onChange={handleChange}
              placeholder="100"
              className="w-full rounded-xl border p-3"
            />

          </div>

          {/* Status */}

          <div>

            <label className="mb-2 block font-semibold">
              Status
            </label>

            <select
              name="status"
              value={product.status}
              onChange={handleChange}
              className="w-full rounded-xl border p-3"
            >
              <option>Active</option>
              <option>Inactive</option>
            </select>

          </div>

        </div>

        {/* Description */}

        <div className="mt-6">

          <label className="mb-2 block font-semibold">
            Description
          </label>

          <textarea
            rows="5"
            name="description"
            value={product.description}
            onChange={handleChange}
            placeholder="Write product description..."
            className="w-full rounded-xl border p-3"
          />

        </div>

        {/* Upload */}

        <div className="mt-6">

          <label className="mb-3 block font-semibold">
            Product Image
          </label>

          <label className="flex cursor-pointer flex-col items-center justify-center rounded-2xl border-2 border-dashed border-blue-300 bg-blue-50 p-10 transition hover:bg-blue-100">

            <FaCloudUploadAlt
              size={55}
              className="mb-4 text-blue-600"
            />

            <p className="font-semibold">
              Click to Upload Product Image
            </p>

            <span className="mt-2 text-sm text-gray-500">
              JPG, PNG (Max 5 MB)
            </span>

            <input
              type="file"
              className="hidden"
            />

          </label>

        </div>

        {/* Buttons */}

        <div className="mt-10 flex gap-5">

          <button
            type="submit"
            className="flex items-center gap-2 rounded-xl bg-blue-600 px-8 py-3 font-semibold text-white transition hover:bg-blue-700"
          >
            <FaSave />
            Save Product
          </button>

          <button
            type="reset"
            className="flex items-center gap-2 rounded-xl border border-gray-300 px-8 py-3 font-semibold transition hover:bg-gray-100"
          >
            <FaUndo />
            Reset
          </button>

        </div>

      </form>

    </div>
  );
};

export default AddProduct;