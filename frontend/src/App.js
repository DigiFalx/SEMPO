import { useState } from "react";

function App() {
  const [caption, setCaption] = useState("");
  const [calendar, setCalendar] = useState("");

  const getCaption = async () => {
    const res = await fetch("/ai/caption", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ brand: "SEMPO", topic: "AI tools", platform: "instagram" })
    });
    const data = await res.json();
    setCaption(data.captions);
  };

  const getCalendar = async () => {
    const res = await fetch("/ai/calendar", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ brand: "SEMPO", niche: "digital marketing", days: 30 })
    });
    const data = await res.json();
    setCalendar(data.calendar);
  };

  return (
    <div className="p-6">
      <h1 className="text-xl font-bold">SEMPO - AI Scheduler</h1>
      <button onClick={getCaption}>Generate Captions</button>
      <button onClick={getCalendar}>Generate Calendar</button>
      {caption && <pre>{caption}</pre>}
      {calendar && <pre>{calendar}</pre>}
    </div>
  );
}

export default App;
