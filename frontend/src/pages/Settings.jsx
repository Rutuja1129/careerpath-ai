// He file kay karta: Settings page: theme, password change aani logout.
import {useEffect, useState} from "react";
import {useNavigate} from "react-router-dom";
import {api, getUser} from "../api.js";
import {Button, Card, ErrorBox} from "../components/ui.jsx";

export function Settings() {
  const navigate = useNavigate();
  const [theme, setTheme] = useState(() => localStorage.getItem("theme") || "Light");
  const [pw, setPw] = useState({current: "", next: ""});
  const [note, setNote] = useState(""); const [error, setError] = useState("");
  useEffect(() => { localStorage.setItem("theme", theme);
    const dark = theme === "Dark" || (theme === "System" && window.matchMedia("(prefers-color-scheme: dark)").matches);
    document.body.dataset.theme = dark ? "dark" : "light"; }, [theme]);
  const changePassword = async () => { setError(""); setNote("");
    if (pw.next.length < 6) return setError("New password must be at least 6 characters.");
    try {
      const d = await api("/api/change-password", {method: "POST",
        body: {current_password: pw.current, new_password: pw.next}});
      setNote(d.message); setPw({current: "", next: ""});
    } catch (e) { setError(e.message); }
  };
  const logout = async () => {
    try { await api("/api/logout", {method: "POST", body: {}}); } catch { /* clear anyway */ }
    localStorage.removeItem("token"); localStorage.removeItem("user");
    localStorage.removeItem("assessmentResult"); navigate("/login");
  };
  return <div className="page"><Card><h2>Settings</h2><div className="settings-row">
    <div><h3>Account Settings</h3><p>Email</p>
      <input value={getUser().email || ""} placeholder="No email saved yet" readOnly/>
      <p>Change Password</p>
      <input type="password" value={pw.current} placeholder="Current password"
        onChange={e => setPw({...pw, current: e.target.value})} autoComplete="current-password"/>
      <input type="password" value={pw.next} placeholder="New password (min 6 characters)"
        onChange={e => setPw({...pw, next: e.target.value})} autoComplete="new-password"/>
      <button onClick={changePassword}>Change Password</button>
      <ErrorBox error={error}/>{note && <p className="muted">{note}</p>}</div>
    <div><h3>Preferences</h3><p>Theme</p><div className="theme-buttons">
      {["Light", "Dark", "System"].map(x =>
        <button onClick={() => setTheme(x)} className={theme === x ? "chosen" : ""} key={x}>{x}</button>)}
    </div></div></div>
    <Button className="danger" onClick={logout}>Logout</Button></Card></div>;
}
