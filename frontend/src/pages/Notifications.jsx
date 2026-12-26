// He file kay karta: Notifications page: sadhya fakt reminder messages ahet.
import {Card} from "../components/ui.jsx";

export function Notifications() {
  return <div className="page"><Card><h2>Notifications</h2><p>Stay updated on your learning journey!</p>
    {["Complete the assessment and check your AI recommendation.",
      "Complete the next step of your roadmap today.",
      "Do not forget to tick completed modules on the Roadmap page."]
      .map((x, i) => <div className="notification" key={x}><span>{["🤖", "🎯", "✓"][i]}</span>
        <div><b>{x}</b><small>Reminder</small></div></div>)}
  </Card></div>;
}
