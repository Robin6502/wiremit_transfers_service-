import React, { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import api from "../api";

function Dashboard() {
  const [customer, setCustomer] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    const fetchCustomer = async () => {
      try {
        const response = await api.get("/auth/me");
        setCustomer(response.data);
      } catch (err) {
        console.error("Dashboard error:", err.response?.data || err);
        setError(
          err.response?.data?.detail || "Could not load your account details."
        );
      } finally {
        setLoading(false);
      }
    };

    fetchCustomer();
  }, []);

  if (loading) {
    return <div className="page"><h2>Loading dashboard...</h2></div>;
  }

  return (
    <div className="page">
      <h2>Dashboard</h2>

      {error && <p className="error">{error}</p>}

      <h3>Welcome, {customer?.full_name || "Customer"}</h3>

      <p>Welcome to your Wiremit transfer account.</p>

      <div className="dashboard-links">
        <Link to="/beneficiaries">Manage Beneficiaries</Link>
        <Link to="/transfers">Money Transfers</Link>
      </div>
    </div>
  );
}

export default Dashboard;