// He file kay karta: Career Test page: prashna ek-ek karun vicharto, answers backend la pathavto.
import {useState} from "react";
import {useNavigate} from "react-router-dom";
import {api} from "../api.js";
import {Button, Card, ErrorBox} from "../components/ui.jsx";
import {questions} from "../data.js";

export function Assessment() {
  const navigate = useNavigate();
  const [step, setStep] = useState(0); const [answers, setAnswers] = useState({});
  const [error, setError] = useState(""); const [busy, setBusy] = useState(false);
  const current = questions[step]; const selected = answers[current.key] || [];
  const toggle = (value) => { setError(""); setAnswers(prev => {
    const cur = prev[current.key] || [];
    return {...prev, [current.key]: current.multi
      ? (cur.includes(value) ? cur.filter(y => y !== value) : [...cur, value]) : [value]};
  });};
  const next = async () => {
    if (selected.length === 0) return setError("Please select at least one option to continue.");
    setError("");
    if (step < questions.length - 1) return setStep(step + 1);
    setBusy(true);
    try {
      const data = await api("/api/assessment", {method: "POST",
        body: {answers, skills: answers.skills || []}});
      localStorage.setItem("assessmentResult", JSON.stringify(data.result));
      navigate("/results");
    } catch (err) { setError(err.message); } finally { setBusy(false); }
  };
  const back = () => { setError(""); if (step === 0) navigate("/"); else setStep(step - 1); };
  return <div className="page narrow"><Card>
    <div className="progress-line"><span style={{width: ((step + 1) / questions.length) * 100 + "%"}}/></div>
    <div className="step-count">{step + 1}/{questions.length}</div>
    <h2 className="center">{current.q}</h2>
    <p className="center muted">{current.multi ? "Select all that apply" : "Select one option"}</p>
    <div className="option-grid">{current.options.map(([a, b]) =>
      <button type="button" key={a} aria-pressed={selected.includes(a)} onClick={() => toggle(a)}
        className={"option " + (selected.includes(a) ? "selected" : "")}><b>{a}</b>{b && <small>{b}</small>}</button>)}</div>
    <ErrorBox error={error}/>
    <div className="actions"><Button className="light" onClick={back}>Back</Button>
      <Button onClick={next} disabled={busy}>{busy ? "Saving..." : step === questions.length - 1 ? "Finish" : "Next"}</Button></div>
  </Card></div>;
}
