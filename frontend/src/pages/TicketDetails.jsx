import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import api from "../api/axios";

export default function TicketDetails() {
  const { id } = useParams();
  const [ticket, setTicket] = useState(null);
  const [status, setStatus] = useState("");

  const fetchTicket = async () => {
    try {
      const res = await api.get(`/ticket/${id}`);
      setTicket(res.data);
      setStatus(res.data.status);
    } catch {
      alert("Ticket not found");
    }
  };

  const updateStatus = async () => {
    try {
      await api.patch(`/ticket/${id}/status`, { status });
      alert("Status updated");
    } catch {
      alert("You are not allowed to update status");
    }
  };

  useEffect(() => {
    fetchTicket();
  }, []);
  
  if (!ticket) return <p>Loading...</p>;

  return (
    <div>
      <h2>{ticket.title}</h2>
      <p>{ticket.description}</p>

      <select value={status} onChange={(e) => setStatus(e.target.value)}>
        <option value="OPEN">OPEN</option>
        <option value="IN_PROGRESS">IN_PROGRESS</option>
        <option value="RESOLVED">RESOLVED</option>
      </select>

      <button onClick={updateStatus}>Update Status</button>
    </div>
  );
}
