import { Outlet } from "react-router-dom";

import Navbar from "../components/common/Navbar";
import Sidebar from "../components/common/Sidebar";
import Footer from "../components/common/Footer";

const CustomerLayout = () => {
  return (
    <div className="flex min-h-screen bg-gray-100">

      {/* Sidebar */}
      <Sidebar />

      {/* Main Content */}
      <div className="flex flex-1 flex-col">

        <Navbar />

        <main className="flex-1 p-6">
          <Outlet />
        </main>

        <Footer />

      </div>

    </div>
  );
};

export default CustomerLayout;