// He file kay karta: website cha varcha bhag (header + menu).
// Header, mobile menu, aani login nasel tar login page var pathavne.
import {Link, Navigate, useLocation, useNavigate} from "react-router-dom";
import {getUser} from "../api.js";

// Login nasel tar page dakhavat nahi, login page var pathavto.
export function RequireAuth({children}) {
  return localStorage.getItem("token") ? children : <Navigate to="/login" replace/>;
}


const nav = [
  ["Home", "/"], ["Career Test", "/assessment"], ["Roadmap", "/roadmap"],
  ["Progress", "/progress"], ["Resources", "/resources"], ["AI Mentor", "/mentor"],
];

export function AppShell({children}) {
  const location = useLocation();
  const hideNav = ["/login", "/signup"].includes(location.pathname);
  return <div className="app">{!hideNav && <Header/>}<main>{children}</main>{!hideNav && <MobileNav/>}</div>;
}
function Header() {
  const location = useLocation(); const navigate = useNavigate();
  const active = (p) => location.pathname === p || (p !== "/" && location.pathname.startsWith(p));
  return <header className="topbar">
    <Link className="brand" to="/">◉ <span>CareerPath AI</span></Link>
    <nav>{nav.map(([label, path]) => <Link key={path} className={active(path) ? "active" : ""} to={path}>{label}</Link>)}</nav>
    <div className="head-actions">
      <Link to="/notifications" className="ghost-btn" aria-label="Notifications">🔔</Link>
      <Link to="/profile" className="avatar" aria-label="Profile">{(getUser().name || "S")[0].toUpperCase()}</Link>
      <button className="ghost-btn" aria-label="Settings" onClick={() => navigate("/settings")}>⚙</button>
    </div>
  </header>;
}
function MobileNav() {
  const location = useLocation();
  const active = (p) => location.pathname === p || (p !== "/" && location.pathname.startsWith(p));
  return <nav className="mobile-nav">{nav.map(([label, path]) =>
    <Link key={path} className={active(path) ? "active" : ""} to={path}>{label.replace("Career Test", "Test").replace("AI Mentor", "Mentor")}</Link>)}</nav>;
}
