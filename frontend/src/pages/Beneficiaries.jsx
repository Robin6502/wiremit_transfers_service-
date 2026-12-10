import { useEffect, useState } from "react";
import api from "../api";
import React from "react";

function Beneficiaries() {
  const [recipients, setRecipients] = useState([]);
  const [fullName, setFullName] = useState("");
  const [accountNumber, setAccountNumber] = useState("");
  const [message, setMessage] = useState("");

  const loadRecipients = async () => {
    const response = await api.get("/recipients/");
    setRecipients(response.data);
  };

  useEffect(() => {
    loadRecipients().catch(console.error);
  }, []);

  const addRecipient = async (e) => {
    e.preventDefault();

    try {
      await api.post("/recipients/", {
        full_name: fullName,
        account_number: accountNumber,
      });

      setFullName("");
      setAccountNumber("");
      setMessage("Beneficiary added successfully.");
      await loadRecipients();
    } catch (err) {
      setMessage(err.response?.data?.detail || "Could not add beneficiary.");
    }
  };

  return (
    <div className="page">
      <h2>Beneficiaries</h2>

      <form onSubmit={addRecipient}>
        <input
          placeholder="Beneficiary full name"
          value={fullName}
          onChange={(e) => setFullName(e.target.value)}
          required
        />

        <input
          placeholder="Account number"
          value={accountNumber}
          onChange={(e) => setAccountNumber(e.target.value)}
          required
        />

        <button type="submit">Add Beneficiary</button>
      </form>

      <p>{message}</p>

      <h3>Your beneficiaries</h3>

      {recipients.map((recipient) => (
        <div className="item" key={recipient.id}>
          {recipient.full_name} — {recipient.account_number}
        </div>
      ))}
    </div>
  );
}

export default Beneficiaries;