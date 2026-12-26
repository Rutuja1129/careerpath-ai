// He file kay karta: Skill Gap page: konta skill ahe, konta shikaycha — backend calculate karto.
import {useEffect, useState} from "react";
import {api, getUser} from "../api.js";
import {Card, ErrorBox} from "../components/ui.jsx";
import {useLatestResult} from "../hooks/useLatestResult.js";

export function SkillGap() {
  const {result} = useLatestResult();
  const [careers, setCareers] = useState([]); const [career, setCareer] = useState("");
  const [data, setData] = useState(null); const [error, setError] = useState("");
  useEffect(() => { api("/api/careers", {auth: false}).then(d => {
    setCareers(d.careers); setCareer(result?.top_career || d.careers[0]);
  }).catch(e => setError(e.message)); }, [result?.top_career]);
  useEffect(() => { if (!career) return;
    api("/api/analyze", {method: "POST", auth: false,
      body: {career, skills: result?.skills || getUser().skills || []}})
      .then(setData).catch(e => setError(e.message));
  }, [career]);
  return <div className="page"><Card>
    <div className="title-row"><div><h2>Skill Gap Analysis</h2>
      <p>Compare your skills with what this career needs.</p></div>
      <select value={career} onChange={e => setCareer(e.target.value)} aria-label="Career">
        {careers.map(c => <option key={c}>{c}</option>)}</select></div>
    <ErrorBox error={error}/>
    {data && <div className="skill-cols">
      <div><h3>Skills You Have ({data.matched_skills.length})</h3>
        {data.matched_skills.length ? data.matched_skills.map(s =>
          <div className="skill-row" key={s}><span>✓ {s}</span><b>100%</b>
          <div className="mini-bar"><i className="good" style={{width: "100%"}}/></div></div>)
          : <p className="muted">No required skills matched yet.</p>}</div>
      <div><h3>Skills to Improve ({data.missing_skills.length})</h3>
        {data.missing_skills.map(s =>
          <div className="skill-row" key={s}><span>✕ {s}</span><b>0%</b>
          <div className="mini-bar"><i style={{width: "4%"}}/></div></div>)}</div>
    </div>}
    {data && <div className="notice">💡 Readiness: {data.readiness_score}% — focus first on {data.priority_skills.join(", ") || "projects"}.</div>}
  </Card></div>;
}
