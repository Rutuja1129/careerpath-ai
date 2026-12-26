// He file kay karta: saglya pages var vaparnare lahan UI pieces.
// Card, Button aani ErrorBox — ekda lihile, saglikde vaparta yetat.
import {Link} from "react-router-dom";

export const Card = ({children, className = ""}) => <section className={"card " + className}>{children}</section>;
export const Button = ({children, to, onClick, className = "", disabled}) => to
  ? <Link className={"btn " + className} to={to}>{children}</Link>
  : <button className={"btn " + className} onClick={onClick} disabled={disabled}>{children}</button>;
export const ErrorBox = ({error}) => error ? <div className="form-error" role="alert">{error}</div> : null;
