// He file kay karta: Login page: email + password gheun backend la check karayla pathavto.
import {useState} from "react";
import {Link, useNavigate} from "react-router-dom";
import {api, saveSession} from "../api.js";
import {Card, ErrorBox} from "../components/ui.jsx";

export function Login() {
  const navigate = useNavigate();
  const [email, setEmail] = useState(""); const [password, setPassword] = useState("");
  const [error, setError] = useState(""); const [busy, setBusy] = useState(false);
  const login = async (e) => { e.preventDefault();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return setError("Please enter a valid email address.");
    if (password.length < 6) return setError("Password must be at least 6 characters.");
    setBusy(true); setError("");
    try {
      const data = await api("/api/login", {method: "POST", auth: false, body: {email, password}});
      saveSession(data); navigate("/");
    } catch (err) { setError(err.message); } finally { setBusy(false); }
  };
  return <div className="auth-page">
    <div className="auth-visual"><div className="mini-brand">◉ CareerPath AI</div><div className="auth-art">🎓</div>
      <h1>Discover<br/>Your Best<br/><span>Career Path</span></h1><p>AI powered guidance for a brighter future</p>
      <div className="books">▰ ▰ ▰ ▰</div></div>
    <Card className="auth-card"><h2>Welcome Back</h2><p>Login to continue your journey</p>
      <form onSubmit={login} noValidate>
        <label>Email<input type="email" value={email} onChange={e => setEmail(e.target.value)} placeholder="Enter your email" autoComplete="email"/></label>
        <label>Password<input type="password" value={password} onChange={e => setPassword(e.target.value)} placeholder="Enter your password" autoComplete="current-password"/></label>
        <ErrorBox error={error}/>
        <button className="btn auth-submit" type="submit" disabled={busy}>{busy ? "Logging in..." : "Login"}</button>
      </form>
      <small>Don't have an account? <Link to="/signup">Sign Up</Link></small>
    </Card></div>;
}
