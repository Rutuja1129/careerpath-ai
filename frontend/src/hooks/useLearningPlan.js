// He file kay karta: backend madhun day-wise learning plan gheto.
// Roadmap aani Progress donhi pages he vapartat.
import {useEffect, useState} from "react";
import {api} from "../api.js";

export function useLearningPlan(career) {
  const [plan, setPlan] = useState(null);
  const [error, setError] = useState("");
  useEffect(() => {
    if (!career) return;
    api("/api/learning-plan/" + encodeURIComponent(career))
      .then(setPlan)
      .catch(e => setError(e.message));
  }, [career]);
  // Tick/test nantar navin progress ikde update hota.
  const setProgress = (progress) =>
    setPlan(prev => prev ? {...prev, progress} : prev);
  return {plan, error, setProgress};
}
