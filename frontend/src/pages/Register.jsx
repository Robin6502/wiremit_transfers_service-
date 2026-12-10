import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import api from "../api";

function Register() {
  const [form, setForm] = useState({
    full_name: "",
    email: "",
    password: "",
  });

  const [error, setError] = useState("");
  const navigate = useNavigate();

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleRegister = async (e) => {
    e.preventDefault();

    try {
      await api.post("/auth/register", form);
      navigate("/");
    } catch (err) {
      setError(err.response?.data?.detail || "Registration failed.");
    }
  };

  return (
    <div className="card">
      <h1>Wiremit</h1>
      <h2>Create an account</h2>

      <form onSubmit={handleRegister}>
        <input
          name="full_name"
          placeholder="Full name"
          value={form.full_name}
          onChange={handleChange}
          required
        />

        <input
          name="email"
          type="email"
          placeholder="Email address"
          value={form.email}
          onChange={handleChange}
          required
        />

        <input
          name="password"
          type="password"
          placeholder="Password (at least 8 characters)"
          value={form.password}
          onChange={handleChange}
          minLength="8"
          required
        />

        <button type="submit">Register</button>
      </form>

      {error && <p className="error">{error}</p>}

      <p>Already registered? <Link to="/">Login</Link></p>
    </div>
  );
}

export default Register;