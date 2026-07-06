const Input = ({
  label,
  type = "text",
  name,
  value,
  onChange,
  placeholder,
  required = false,
  disabled = false,
}) => {
  return (
    <div className="space-y-1">
      {label && (
        <label
          htmlFor={name}
          className="block text-sm font-medium text-gray-700"
        >
          {label}
        </label>
      )}

      <input
        id={name}
        type={type}
        name={name}
        value={value}
        onChange={onChange}
        placeholder={placeholder}
        required={required}
        disabled={disabled}
        className="
          w-full rounded-lg border border-gray-300
          px-4 py-2.5 text-sm
          focus:border-blue-500
          focus:ring-2 focus:ring-blue-500
          focus:outline-none
          disabled:bg-gray-100
          disabled:cursor-not-allowed
        "
      />
    </div>
  );
};

export default Input;