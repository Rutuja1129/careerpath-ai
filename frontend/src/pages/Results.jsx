// He file kay karta: Results page: backend ne dilele career matches dakhavto.
import {AiRecommendation} from "../components/AiRecommendation.jsx";
import {NoResult} from "../components/NoResult.jsx";
import {Button, Card, ErrorBox} from "../components/ui.jsx";
import {useLatestResult} from "../hooks/useLatestResult.js";

export function Results() {
  const {result, error} = useLatestResult();
  if (!result) return <><ErrorBox error={error}/><NoResult/></>;
  const colors = ["purple", "blue", "green", "orange", "red"];
  return <div className="page">
    <div className="title-row"><div><h2>Your Career Matches</h2>
      <p>These matches are based on your interests, skills and answers.</p></div></div>
    <ErrorBox error={error}/>
    <div className="results-grid">
      <Card><h3>Top Career Matches</h3>
        {result.matches.map((m, i) => <div className="match" key={m.career}>
          <div className={"rank " + colors[i % 5]}>{m.career[0]}</div>
          <div className="match-main"><b>{m.career}</b>
            <div className="bar"><i className={colors[i % 5]} style={{width: m.match + "%"}}/></div></div>
          <strong>{m.match}% Match</strong></div>)}
      </Card>
      <Card><h3>Your top career: {result.top_career}</h3>
        <p>Readiness score: <b>{result.analysis.readiness_score}%</b></p>
        <p>Skills you already have: {result.analysis.matched_skills.join(", ") || "—"}</p>
        <p>Skills to learn: {result.analysis.missing_skills.join(", ") || "—"}</p>
        <Button to="/roadmap">View Roadmap</Button>
      </Card>
    </div>
    <AiRecommendation/>
  </div>;
}
