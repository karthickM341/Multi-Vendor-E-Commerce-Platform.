const Footer = () => {
  const year = new Date().getFullYear();

  return (
    <footer className="bg-gray-900 text-white py-4 px-6 border-t border-gray-700">
      <div className="flex flex-col md:flex-row justify-between items-center">
        <p className="text-sm">
          © {year} Multi-Vendor E-Commerce Platform. All rights reserved.
        </p>

        <div className="flex gap-6 mt-2 md:mt-0">
          <a
            href="#"
            className="text-sm hover:text-blue-400 transition"
          >
            Privacy Policy
          </a>

          <a
            href="#"
            className="text-sm hover:text-blue-400 transition"
          >
            Terms & Conditions
          </a>

          <a
            href="#"
            className="text-sm hover:text-blue-400 transition"
          >
            Contact
          </a>
        </div>
      </div>
    </footer>
  );
};

export default Footer;