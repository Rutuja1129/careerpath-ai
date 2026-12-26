// He file kay karta: website suru karaycha entry point. Fakt 3 lines.
// App.jsx madhe sagle pages jodle ahet.
import {createRoot} from "react-dom/client";
import {App} from "./App.jsx";
import "./styles.css";

createRoot(document.getElementById("root")).render(<App/>);
