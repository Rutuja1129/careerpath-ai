// He file kay karta: backend sobat bolaycha sagla code ikde ahe.
// Saglya pages api() vapartat. Logic backend (Python) madhe hote,
// he file fakt data pathavte aani answer gheun yete.
// Backend API address. Change in frontend/.env if needed (VITE_API_URL).
const API = (import.meta.env.VITE_API_URL || "http://127.0.0.1:5000").replace(/\/$/, "");

export async function api(path, {method = "GET", body, auth = true} = {}) {
  let res;
  try {
    res = await fetch(API + path, {
      method,
      headers: {
        "Content-Type": "application/json",
        ...(auth && localStorage.getItem("token")
          ? {Authorization: "Bearer " + localStorage.getItem("token")} : {}),
      },
      body: body ? JSON.stringify(body) : undefined,
    });
  } catch {
    throw new Error("Cannot connect to the backend. First run `python app.py` in the Backend terminal, then try again.");
  }
  const data = await res.json().catch(() => ({}));
  if (!res.ok || data.success === false) {
    throw new Error(data.message || "Something went wrong. Please try again.");
  }
  return data;
}

export const getUser = () => { try { return JSON.parse(localStorage.getItem("user") || "{}"); } catch { return {}; } };
export const saveSession = (data) => {
  localStorage.setItem("token", data.token);
  localStorage.setItem("user", JSON.stringify(data.user));
};
