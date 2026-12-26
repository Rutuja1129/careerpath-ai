// He file kay karta: Home / Dashboard page: welcome message, feature cards, AI box.
import {useState} from "react";
import {Link, useNavigate} from "react-router-dom";
import {getUser} from "../api.js";
import {AiRecommendation} from "../components/AiRecommendation.jsx";

export function Home() {
  const navigate = useNavigate(); const [query, setQuery] = useState("");
  const firstName = (getUser().name || "").split(" ")[0];
  return <div className="page">
    <div className="hero dashboard-hero"><div>
      <span className="eyebrow">✨ Personalized AI Career Navigator</span>
      <h1>Hi{firstName ? " " + firstName : ""}! 👋<br/><span>Let's find your perfect career path</span></h1>
      <p>Take an assessment, discover career options, and get a personalized roadmap.</p>
      <form className="searchbar" onSubmit={e => {e.preventDefault(); navigate("/assessment");}}>⌕
        <input value={query} onChange={e => setQuery(e.target.value)} placeholder="Ask anything about careers..." aria-label="Career question"/>
        <button className="btn" type="submit">Get Started</button></form>
    </div>
    <div className="hero-quote">“A small step<br/>today leads to<br/><b>a big future<br/>tomorrow</b>”<div className="girl">👩🏻‍💻</div></div></div>
    <div className="four-grid">
      <Feature icon="◉" title="Career Assessment" text="Find careers that match your interests" to="/assessment"/>
      <Feature icon="◈" title="Skill Gap Analysis" text="Know what skills you need to improve" to="/skill-gap"/>
      <Feature icon="▣" title="Personalized Roadmap" text="Step by step learning plan" to="/roadmap"/>
      <Feature icon="✓" title="Track Progress" text="Stay motivated and achieve your goals" to="/progress"/>
    </div>
    <AiRecommendation/>
  </div>;
}
function Feature({icon, title, text, to}) {
  return <Link to={to} className="feature card"><div className="feature-icon">{icon}</div><h3>{title}</h3><p>{text}</p></Link>;
}
