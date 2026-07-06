// Save Data
export const setStorage = (key, value) => {
  localStorage.setItem(key, JSON.stringify(value));
};

// Get Data
export const getStorage = (key) => {
  const value = localStorage.getItem(key);
  return value ? JSON.parse(value) : null;
};

// Remove Data
export const removeStorage = (key) => {
  localStorage.removeItem(key);
};

// Clear Storage
export const clearStorage = () => {
  localStorage.clear();
};