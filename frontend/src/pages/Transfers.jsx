import { useEffect, useState } from "react";
import api from "../api";
import React from "react";

function Transfers() {
  const [recipients, setRecipients] = useState([]);
  const [transfers, setTransfers] = useState([]);
  const [recipientId, setRecipientId] = useState("");
  const [amount, setAmount] = useState("");
  const [message, setMessage] = useState("");

  const loadData = async () => {
    const [recipientResponse, transferResponse] = await Promise.all([
      api.get("/recipients/"),
      api.get("/transfers"),
    ]);

    setRecipients(recipientResponse.data);
    setTransfers(transferResponse.data);
  };

  useEffect(() => {
    loadData().catch(console.error);
  }, []);

  const sendMoney = async (e) => {
    e.preventDefault();

    try {
      const response = await api.post("/transfers", {
        recipient_id: Number(recipientId),
        amount: Number(amount),
      });

      setMessage(
        `Transfer created. Fee: ${response.data.fee}. Total: ${response.data.total}`
      );

      setAmount("");
      setRecipientId("");
      await loadData();
    } catch (err) {
      setMessage(err.response?.data?.detail || "Transfer could not be created.");
    }
  };

  return (
    <div className="page">
      <h2>Money Transfers</h2>

      <form onSubmit={sendMoney}>
        <select
          value={recipientId}
          onChange={(e) => setRecipientId(e.target.value)}
          required
        >
          <option value="">Select beneficiary</option>

          {recipients.map((recipient) => (
            <option key={recipient.id} value={recipient.id}>
              {recipient.full_name}
            </option>
          ))}
        </select>

        <input
          type="number"
          placeholder="Amount"
          min="10"
          max="1000"
          step="0.01"
          value={amount}
          onChange={(e) => setAmount(e.target.value)}
          required
        />

        <button type="submit">Create Transfer</button>
      </form>

      <p>{message}</p>

      <h3>Transfer History</h3>

      {transfers.map((transfer) => (
        <div className="item" key={transfer.id}>
          Transfer #{transfer.id} — {transfer.amount} — {transfer.status}
        </div>
      ))}
    </div>
  );
}

export default Transfers;