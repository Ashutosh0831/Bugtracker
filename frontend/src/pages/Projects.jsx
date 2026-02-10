import { useEffect, useState } from "react";
import api from "../api/axios";
import { useNavigate } from "react-router-dom";

export default function Projects() {
  const [projects, setProjects] = useState([]);
  const [name, setName] = useState("");
  const [key, setKey] = useState("");
  const navigate = useNavigate();

 

  const fetchProjects = async () => {
    try {
      const res = await api.get("/project/");
      setProjects(res.data);
    } catch (err) {
      alert("Failed to load projects");
    }
  };

   useEffect(() => {
    fetchProjects();
  }, []);

  const createProject = async (e) => {
    e.preventDefault();
    try {
      await api.post("/project/", { name, key });
      setName("");
      setKey("");
      fetchProjects();
    } catch (err) {
      alert(err.response?.data?.detail || "Project creation failed");
    }
  };

  return (
    <div>
      <h2>Projects</h2>

      <form onSubmit={createProject}>
        <input
          placeholder="Project Name"
          value={name}
          onChange={(e) => setName(e.target.value)}
          required
        />
        <input
          placeholder="Project Key"
          value={key}
          onChange={(e) => setKey(e.target.value)}
          required
        />
        <button type="submit">Create Project</button>
      </form>

      <ul>
        {projects.map((project) => (
          <li
            key={project.id}
            style={{ cursor: "pointer" }}
            onClick={() => navigate(`/project/${project.id}`)}
          >
            {project.name} ({project.key})
          </li>
        ))}
      </ul>
    </div>
  );
}
