// He file kay karta: assessment kela nasel tar dakhavaycha message.
import {Button, Card} from "./ui.jsx";

export const NoResult = () => <div className="page narrow"><Card className="center">
  <h2>You have not taken the assessment yet</h2><p>Take the career test first, then your results will appear here.</p>
  <Button to="/assessment">Start Career Test</Button></Card></div>;
