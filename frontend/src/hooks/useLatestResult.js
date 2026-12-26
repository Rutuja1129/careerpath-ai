// He file kay karta: shevat cha assessment result backend madhun gheto.
// Results, Roadmap, Progress, Resources pages he vapartat.
import {useEffect, useState} from "react";
import {api} from "../api.js";

export function useLatestResult() {
  const [result, setResult] = useState(() => {
    try { return JSON.parse(localStorage.getItem("assessmentResult") || "null"); } catch { return null; }
  });
  const [error, setError] = useState("");
  useEffect(() => {
    api("/api/assessment/latest").then(d => {
      if (d.result) { setResult(d.result); localStorage.setItem("assessmentResult", JSON.stringify(d.result)); }
    }).catch(e => setError(e.message));
  }, []);
  return {result, error};
}
