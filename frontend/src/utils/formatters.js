// Format Currency
export const formatCurrency = (amount) => {
  return new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 0,
  }).format(amount);
};

// Format Date
export const formatDate = (date) => {
  return new Date(date).toLocaleDateString("en-IN", {
    day: "2-digit",
    month: "short",
    year: "numeric",
  });
};

// Capitalize Text
export const capitalize = (text = "") => {
  return text.charAt(0).toUpperCase() + text.slice(1).toLowerCase();
};

// Truncate Long Text
export const truncate = (text = "", length = 40) => {
  return text.length > length
    ? `${text.substring(0, length)}...`
    : text;
};