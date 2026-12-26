// He file kay karta: Profile page: user chi mahiti dakhavto aani edit/save karto.
import {useEffect, useState} from "react";
import {api, getUser} from "../api.js";
import {Button, Card, ErrorBox} from "../components/ui.jsx";

export function Profile() {
  const [user, setUser] = useState(getUser()); const [editing, setEditing] = useState(false);
  const [form, setForm] = useState({}); const [error, setError] = useState(""); const [msg, setMsg] = useState("");
  useEffect(() => { api("/api/me").then(d => {
    setUser(d.user); localStorage.setItem("user", JSON.stringify(d.user));
  }).catch(e => setError(e.message)); }, []);
  const startEdit = () => { setForm({name: user.name || "", education: user.education || "",
    location: user.location || "", interests: user.interests || ""}); setEditing(true); setMsg(""); };
  const save = async () => { setError("");
    try {
      const d = await api("/api/profile", {method: "PUT", body: form});
      setUser(d.user); localStorage.setItem("user", JSON.stringify(d.user));
      setEditing(false); setMsg("Profile saved successfully!");
    } catch (e) { setError(e.message); }
  };
  const displayName = user.name || "Student";
  return <div className="page"><Card>
    <div className="profile-head"><div className="big-avatar">{displayName[0].toUpperCase()}</div>
      <div><h2>{displayName}</h2><p>Student</p>
      {!editing && <Button className="small" onClick={startEdit}>Edit Profile</Button>}</div></div>
    <ErrorBox error={error}/>{msg && <div className="notice">{msg}</div>}
    {editing ? <div className="profile-form">
      {[["name", "Name"], ["education", "Education"], ["location", "Location"], ["interests", "Interests"]].map(([k, label]) =>
        <label key={k}>{label}<input value={form[k] || ""} onChange={e => setForm({...form, [k]: e.target.value})}/></label>)}
      <div className="actions"><Button className="light" onClick={() => setEditing(false)}>Cancel</Button>
      <Button onClick={save}>Save Profile</Button></div></div>
    : <div className="profile-cols">
      <div><h3>Personal Information</h3>
        {[["Name", displayName], ["Email", user.email || "—"],
          ["Education", user.education || "Not added yet"], ["Location", user.location || "Not added yet"]]
          .map(([a, b]) => <p key={a}><b>{a}</b><span>{b}</span></p>)}</div>
      <div><h3>Preferences</h3>
        {[["Interests", user.interests || "Not added yet"],
          ["Target Career", user.target_career || "Will appear after the assessment"],
          ["Skills", (user.skills || []).join(", ") || "Not added yet"]]
          .map(([a, b]) => <p key={a}><b>{a}</b><span>{b}</span></p>)}</div>
    </div>}
  </Card></div>;
}
