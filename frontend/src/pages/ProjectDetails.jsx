import { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import api from "../api/axios";

export default function ProjectDetails() {
  const { id } = useParams();
  const [project, setProject] = useState(null);
  const [tickets, setTickets] = useState([]);
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const navigate = useNavigate();

  useEffect(() => {
    fetchProject();
    fetchTickets();
  }, []);

  const fetchProject = async () => {
    try {
      const res = await api.get(`/project/${id}`);
      setProject(res.data);
    } catch {
      alert("Project not found");
    }
  };

  const fetchTickets = async () => {
    try {
      const res = await api.get(`/project/${id}/issues`);
      setTickets(res.data);
    } catch {
      alert("Failed to load tickets");
    }
  };

  const createTicket = async (e) => {
    e.preventDefault();
    try {
      await api.post(`/project/${id}/ticket`, {
        title,
        description,
      });
      setTitle("");
      setDescription("");
      fetchTickets();
    } catch (err) {
      alert(err.response?.data?.detail || "Only owner can create tickets");
    }
  };

  if (!project) return <p>Loading...</p>;

  return (
    <div>
      <h2>{project.name}</h2>

      <form onSubmit={createTicket}>
        <input
          placeholder="Ticket Title"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
        />
        <textarea
          placeholder="Description"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
        />
        <button type="submit">Create Ticket</button>
      </form>

      <ul>
        {tickets.map((ticket) => (
          <li
            key={ticket.id}
            onClick={() => navigate(`/ticket/${ticket.id}`)}
            style={{ cursor: "pointer" }}
          >
            {ticket.title} — {ticket.status}
          </li>
        ))}
      </ul>
    </div>
  );
}
