// He file kay karta: Roadmap varcha ek module card.
// Days, topics, lecture link, practice, tick checkbox aani test — sagla ikde.
// Website var dista te sagla English madhe ahe.
import {useState} from "react";
import {api} from "../api.js";
import {Button} from "./ui.jsx";

export function ModuleCard({career, module, onProgress}) {
  const [done, setDone] = useState(module.completed);
  const [testOpen, setTestOpen] = useState(false);
  const [answers, setAnswers] = useState([null, null, null]);
  const [result, setResult] = useState(module.test_result);
  const [message, setMessage] = useState("");
  const [busy, setBusy] = useState(false);

  // Tick kela ki backend database madhe save hota.
  const toggleTick = async () => {
    const next = !done;
    setDone(next); setMessage("");
    try {
      const d = await api("/api/learning-plan/tick", {
        method: "POST",
        body: {career, module_id: module.id, completed: next},
      });
      onProgress(d.progress);
    } catch (e) { setDone(!next); setMessage(e.message); }
  };

  // Test submit: answers backend la jatat, checking Python madhe hote.
  const submitTest = async () => {
    if (answers.includes(null)) {
      setMessage("Please answer all 3 questions first.");
      return;
    }
    setBusy(true); setMessage("");
    try {
      const d = await api("/api/learning-plan/test", {
        method: "POST",
        body: {career, module_id: module.id, answers},
      });
      setResult({score: d.score, passed: d.passed});
      onProgress(d.progress);
      setMessage(d.passed
        ? `Great! You scored ${d.score}/3 — test passed.`
        : `You scored ${d.score}/3. You need at least 2 correct. Watch the lecture again and retry.`);
    } catch (e) { setMessage(e.message); }
    setBusy(false);
  };

  const passed = result?.passed;
  return <div className={"module-card" + (done ? " module-done" : "")}>
    <div className="module-head">
      <span className="phase-dot">{done ? "✓" : module.number}</span>
      <div>
        <h3>Module {module.number}: {module.title}</h3>
        <small>Day {module.day_from}–{module.day_to}</small>
        {passed && <span className="badge-pass">Test passed ({result.score}/3)</span>}
      </div>
    </div>

    <p className="module-label">What you will learn:</p>
    <ul className="topic-list">
      {module.topics.map(t => <li key={t}>{t}</li>)}
    </ul>

    <p className="task">Practice task: {module.practice}</p>

    <div className="module-actions">
      <a className="btn small" href={module.lecture.url}
         target="_blank" rel="noopener noreferrer">
        Watch Lecture ({module.lecture.source}) ↗
      </a>
      <Button className="small light" onClick={() => setTestOpen(!testOpen)}>
        {testOpen ? "Close Test" : passed ? "Take Test Again" : "Take Test"}
      </Button>
      <label className="tick-label">
        <input type="checkbox" checked={done} onChange={toggleTick}/>
        Mark as complete
      </label>
    </div>

    {testOpen && <div className="test-box">
      <h4>Module {module.number} Test — 3 questions, pass with 2 or more correct</h4>
      {module.test.map((t, qi) => <div className="test-q" key={qi}>
        <p><b>Q{qi + 1}.</b> {t.question}</p>
        {t.options.map((opt, oi) => <label className="test-opt" key={oi}>
          <input type="radio" name={module.id + "-" + qi}
                 checked={answers[qi] === oi}
                 onChange={() => setAnswers(
                   answers.map((a, i) => i === qi ? oi : a))}/>
          {opt}
        </label>)}
      </div>)}
      <Button className="small" onClick={submitTest} disabled={busy}>
        {busy ? "Checking..." : "Submit Test"}
      </Button>
    </div>}

    {message && <p className="module-message">{message}</p>}
  </div>;
}
