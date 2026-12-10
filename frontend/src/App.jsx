import React, { useState, useEffect } from "react";
import {
  BrowserRouter,
  Routes,
  Route,
  Link,
  Navigate,
  useNavigate
} from "react-router-dom";

import Login from "./pages/Login";
import Register from "./pages/Register";
import Dashboard from "./pages/Dashboard";
import Beneficiaries from "./pages/Beneficiaries";
import Transfers from "./pages/Transfers";

import "./App.css";

function ProtectedRoute({ children }) {
  return localStorage.getItem("token")
    ? children
    : <Navigate to="/" replace />;
}

function AppContent() {
  const [loggedIn, setLoggedIn] = useState(
    Boolean(localStorage.getItem("token"))
  );

  const navigate = useNavigate();

  useEffect(() => {
    const checkAuth = () => {
      setLoggedIn(Boolean(localStorage.getItem("token")));
    };

    window.addEventListener("authChange", checkAuth);

    return () => {
      window.removeEventListener("authChange", checkAuth);
    };
  }, []);

  const logout = () => {
    localStorage.removeItem("token");
    setLoggedIn(false);
    navigate("/", { replace: true });
  };

  return (
    <>
      {loggedIn && (
        <nav>
          <Link to="/dashboard">Dashboard</Link>
          <Link to="/beneficiaries">Beneficiaries</Link>
          <Link to="/transfers">Transfers</Link>
          <button onClick={logout}>Logout</button>
        </nav>
      )}

      <Routes>
        <Route
          path="/"
          element={loggedIn ? <Navigate to="/dashboard" replace /> : <Login />}
        />

        <Route
          path="/register"
          element={loggedIn ? <Navigate to="/dashboard" replace /> : <Register />}
        />

        <Route
          path="/dashboard"
          element={<ProtectedRoute><Dashboard /></ProtectedRoute>}
        />

        <Route
          path="/beneficiaries"
          element={<ProtectedRoute><Beneficiaries /></ProtectedRoute>}
        />

        <Route
          path="/transfers"
          element={<ProtectedRoute><Transfers /></ProtectedRoute>}
        />

        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </>
  );
}

function App() {
  return (
    <BrowserRouter>
      <AppContent />
    </BrowserRouter>
  );
}

export default App;