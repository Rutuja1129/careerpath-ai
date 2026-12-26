// He file kay karta: konta URL var konta page dakhavaycha (routing).
// Udaharan: /assessment var Assessment page, /profile var Profile page.
import {useEffect} from "react";
import {BrowserRouter, Navigate, Route, Routes} from "react-router-dom";
import {AppShell, RequireAuth} from "./components/AppShell.jsx";
import {Assessment} from "./pages/Assessment.jsx";
import {Home} from "./pages/Home.jsx";
import {Login} from "./pages/Login.jsx";
import {Mentor} from "./pages/Mentor.jsx";
import {Notifications} from "./pages/Notifications.jsx";
import {Profile} from "./pages/Profile.jsx";
import {Progress} from "./pages/Progress.jsx";
import {Resources} from "./pages/Resources.jsx";
import {Results} from "./pages/Results.jsx";
import {Roadmap} from "./pages/Roadmap.jsx";
import {Settings} from "./pages/Settings.jsx";
import {Signup} from "./pages/Signup.jsx";
import {SkillGap} from "./pages/SkillGap.jsx";

export function App() {
  useEffect(() => { const t = localStorage.getItem("theme") || "Light";
    document.body.dataset.theme = (t === "Dark" ||
      (t === "System" && window.matchMedia("(prefers-color-scheme: dark)").matches)) ? "dark" : "light"; }, []);
  return <BrowserRouter><AppShell><Routes>
    <Route path="/login" element={<Login/>}/><Route path="/signup" element={<Signup/>}/>
    <Route path="/" element={<RequireAuth><Home/></RequireAuth>}/>
    <Route path="/assessment" element={<RequireAuth><Assessment/></RequireAuth>}/>
    <Route path="/results" element={<RequireAuth><Results/></RequireAuth>}/>
    <Route path="/skill-gap" element={<RequireAuth><SkillGap/></RequireAuth>}/>
    <Route path="/roadmap" element={<RequireAuth><Roadmap/></RequireAuth>}/>
    <Route path="/progress" element={<RequireAuth><Progress/></RequireAuth>}/>
    <Route path="/resources" element={<RequireAuth><Resources/></RequireAuth>}/>
    <Route path="/mentor" element={<RequireAuth><Mentor/></RequireAuth>}/>
    <Route path="/profile" element={<RequireAuth><Profile/></RequireAuth>}/>
    <Route path="/notifications" element={<RequireAuth><Notifications/></RequireAuth>}/>
    <Route path="/settings" element={<RequireAuth><Settings/></RequireAuth>}/>
    <Route path="*" element={<RequireAuth><Navigate to="/" replace/></RequireAuth>}/>
  </Routes></AppShell></BrowserRouter>;
}
