// He file kay karta: Progress page.
// Progress = tick kelele modules + pass tests, backend Python calculate karto.
import {NoResult} from "../components/NoResult.jsx";
import {Button, Card, ErrorBox} from "../components/ui.jsx";
import {useLatestResult} from "../hooks/useLatestResult.js";
import {useLearningPlan} from "../hooks/useLearningPlan.js";

export function Progress() {
  const {result} = useLatestResult();
  const {plan, error} = useLearningPlan(result?.top_career);
  if (!result) return <NoResult/>;
  const p = plan?.progress;
  return <div className="page"><Card>
    <h2>Your Progress</h2>
    <p>Your {result.top_career} learning plan progress.
      Complete a module and pass its test on the Roadmap page —
      your progress updates here automatically and stays saved
      even after you log out and log in again.</p>
    <ErrorBox error={error}/>
    {!p && !error && <p>Loading your progress...</p>}
    {p && <>
      <div className="progress-layout">
        <div className="circle"
             style={{background: `conic-gradient(#55b977 ${p.percent}%,#e8edf5 0)`}}>
          <b>{p.percent}%</b><span>Overall Progress</span></div>
        <div className="stats">
          <div className="stat"><b>{p.modules_done}/{p.total_modules}</b>
            <span>Modules Completed</span></div>
          <div className="stat"><b>{p.tests_passed}/{p.total_modules}</b>
            <span>Tests Passed</span></div>
          <div className="stat"><b>{p.days_done}/{p.total_days}</b>
            <span>Plan Days Completed</span></div>
          <div className="stat"><b>{p.next_module || "All done"}</b>
            <span>Next Module</span></div>
        </div>
      </div>
      <h3>Modules</h3>
      {plan.modules.map(m => <div className="progress-step" key={m.id}>
        <span>{m.completed ? "✓" : "○"}</span>
        <span>Day {m.day_from}–{m.day_to}: {m.title}
          {m.test_result?.passed
            ? ` — test passed (${m.test_result.score}/3)`
            : " — test not passed yet"}</span>
      </div>)}
      <Button to="/roadmap">Go to Roadmap</Button>
    </>}
  </Card></div>;
}
