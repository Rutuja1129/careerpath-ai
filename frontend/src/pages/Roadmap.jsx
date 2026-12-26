// He file kay karta: Roadmap page — 30 days cha learning plan.
// Pratyek module: lecture, practice, tick checkbox aani test, sagla yach page var.
import {ModuleCard} from "../components/ModuleCard.jsx";
import {NoResult} from "../components/NoResult.jsx";
import {Button, Card, ErrorBox} from "../components/ui.jsx";
import {useLatestResult} from "../hooks/useLatestResult.js";
import {useLearningPlan} from "../hooks/useLearningPlan.js";

export function Roadmap() {
  const {result, error} = useLatestResult();
  const {plan, error: planError, setProgress} =
    useLearningPlan(result?.top_career);
  if (!result) return <><ErrorBox error={error}/><NoResult/></>;
  const p = plan?.progress;
  return <div className="page"><Card>
    <h2>Your 30-Day Learning Plan</h2>
    <p>Career goal: <b>{result.top_career}</b>
      {p && <> · {p.total_days} days plan · {p.total_modules} modules
        · Progress {p.percent}%</>}</p>
    <p>For each module: watch the lecture, do the practice task,
      tick "Mark as complete", then take the test.
      Your tick and test result are saved automatically.</p>
    <ErrorBox error={error || planError}/>
    {!plan && !planError && <p>Loading your plan...</p>}
    {plan?.modules.map(m =>
      <ModuleCard key={m.id} career={result.top_career} module={m}
                  onProgress={setProgress}/>)}
    <Button to="/progress">See My Progress</Button>
  </Card></div>;
}
