import { useState } from "react";
import api from "../api/axios";
import { useNavigate } from "react-router-dom";

export default function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const navigate = useNavigate();

  const handleLogin = async (e) => {
    e.preventDefault();
    try {
      const res = await api.post("/auth/login", {
        email: email,
        password: password,
      });

      localStorage.setItem("token", res.data.access_token);
      navigate("/");
    } catch (err) {
      alert(err.res
        ,"Invalid credentials");
    }
  };

  return (
    <form onSubmit={handleLogin} className="bg-gray-700 flex flex-col mb-0.5">
      <h2 className="text-xl">Login</h2>
      <input placeholder="Email" onChange={(e) => setEmail(e.target.value)} />
      <input
        type="password"
        placeholder="Password"
        onChange={(e) => setPassword(e.target.value)}
      />
      <button type="submit">Login</button>
    </form>
  );
}
