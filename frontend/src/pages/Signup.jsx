// He file kay karta: Sign Up page: navin account banavayla mahiti backend la pathavto.
import {useState} from "react";
import {Link, useNavigate} from "react-router-dom";
import {api, saveSession} from "../api.js";
import {Card, ErrorBox} from "../components/ui.jsx";

export function Signup() {
  const navigate = useNavigate();
  const [form, setForm] = useState({name: "", email: "", password: "", confirm: ""});
  const [error, setError] = useState(""); const [busy, setBusy] = useState(false);
  const set = (k) => (e) => setForm({...form, [k]: e.target.value});
  const signup = async (e) => { e.preventDefault();
    if (form.name.trim().length < 2) return setError("Please enter your full name.");
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email)) return setError("Please enter a valid email address.");
    if (form.password.length < 6) return setError("Password must be at least 6 characters.");
    if (form.password !== form.confirm) return setError("Passwords do not match.");
    setBusy(true); setError("");
    try {
      const data = await api("/api/signup", {method: "POST", auth: false,
        body: {name: form.name.trim(), email: form.email, password: form.password}});
      saveSession(data); navigate("/");
    } catch (err) { setError(err.message); } finally { setBusy(false); }
  };
  return <div className="auth-page">
    <div className="auth-visual signup-visual"><div className="mini-brand">◉ CareerPath AI</div><div className="auth-art">✦</div>
      <h1>Plan<br/><span>Learn</span><br/>Grow<br/>Succeed</h1><p>Start your journey to the right career</p></div>
    <Card className="auth-card"><h2>Create Your Account</h2><p>Start your journey to the right career</p>
      <form onSubmit={signup} noValidate>
        <label>Full Name<input value={form.name} onChange={set("name")} placeholder="Enter your name" autoComplete="name"/></label>
        <label>Email<input type="email" value={form.email} onChange={set("email")} placeholder="Enter your email" autoComplete="email"/></label>
        <label>Password<input type="password" value={form.password} onChange={set("password")} placeholder="Create a password" autoComplete="new-password"/></label>
        <label>Confirm Password<input type="password" value={form.confirm} onChange={set("confirm")} placeholder="Confirm your password" autoComplete="new-password"/></label>
        <ErrorBox error={error}/>
        <button className="btn auth-submit" type="submit" disabled={busy}>{busy ? "Creating account..." : "Sign Up"}</button>
      </form>
      <small>Already have an account? <Link to="/login">Login</Link></small>
    </Card></div>;
}
