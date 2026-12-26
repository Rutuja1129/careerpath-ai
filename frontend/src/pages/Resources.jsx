// He file kay karta: Resources page: career sathi free course links aani projects.
// Course card var click kela ki free course navin tab madhe open hoto.
import {useEffect, useState} from "react";
import {api} from "../api.js";
import {Card, ErrorBox} from "../components/ui.jsx";
import {useLatestResult} from "../hooks/useLatestResult.js";

export function Resources() {
  const {result} = useLatestResult();
  const [items, setItems] = useState([]); const [tab, setTab] = useState("All");
  const [query, setQuery] = useState(""); const [error, setError] = useState("");
  useEffect(() => {
    const career = result?.top_career;
    if (!career) return;
    api("/api/resources/" + encodeURIComponent(career), {auth: false}).then(d => {
      setItems([
        // Course = {title, url, source}; junya format sathi string pan chalel.
        ...d.courses.map(c => typeof c === "string"
          ? {icon: "▶", title: c, type: "Course", url: "", source: ""}
          : {icon: "▶", title: c.title, type: "Course", url: c.url, source: c.source}),
        ...d.projects.map(p => ({icon: "▣", title: p, type: "Project", url: "", source: "Practice project"})),
      ]);
    }).catch(e => setError(e.message));
  }, [result?.top_career]);
  const shown = items.filter(x =>
    (tab === "All" || x.type === tab.slice(0, -1)) &&
    (x.title + " " + x.type + " " + x.source).toLowerCase().includes(query.toLowerCase()));
  return <div className="page"><Card><h2>Learning Resources</h2>
    <p>{result ? "Free courses and practice projects for " + result.top_career + ". Click a course to open it in a new tab."
      : "Take the assessment first, then resources will appear here."}</p>
    <ErrorBox error={error}/>
    <div className="resource-tabs">{["All", "Courses", "Projects"].map(x =>
      <button key={x} className={tab === x ? "tab-active" : ""} onClick={() => setTab(x)}>{x}</button>)}
      <input value={query} onChange={e => setQuery(e.target.value)} placeholder="⌕ Search resources..." aria-label="Search resources"/></div>
    {shown.length === 0 ? <p className="center muted">No resources found.</p> :
      <div className="resource-grid">{shown.map(x => {
        const inner = <><div className="resource-icon">{x.icon}</div>
          <div><h3>{x.title}</h3><p>{x.type}{x.source ? " · " + x.source : ""}</p>
          <small>{x.url ? "Free · Open course ↗" : "Free practice"}</small></div></>;
        return x.url
          ? <a className="resource card" key={x.title} href={x.url} target="_blank" rel="noopener noreferrer">{inner}</a>
          : <div className="resource card" key={x.title}>{inner}</div>;
      })}</div>}
  </Card></div>;
}
