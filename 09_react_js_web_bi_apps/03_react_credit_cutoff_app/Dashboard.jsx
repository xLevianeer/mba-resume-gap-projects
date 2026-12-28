import React, { useState } from "react";

const DATA = [
  {
    "name": "Grade A",
    "val": 10.0,
    "tag": "PD %"
  },
  {
    "name": "Grade D",
    "val": 59.0,
    "tag": "PD %"
  },
  {
    "name": "Grade G",
    "val": 98.4,
    "tag": "PD %"
  }
];

export default function Dashboard() {
  const [query, setQuery] = useState("");
  const filtered = DATA.filter(r => r.name.toLowerCase().includes(query.toLowerCase()));
  return (
    <div className="app">
      <header><h1>React Credit Committee PD Cutoff Viewer</h1></header>
      <div className="kpis">
        <div className="card"><span>Exposure</span><strong>$312.3M</strong></div>
        <div className="card"><span>Optimal Lift</span><strong>+$17.5M</strong></div>
      </div>
      <input placeholder="Filter segment..." value={query} onChange={e => setQuery(e.target.value)} />
      <table>
        <thead><tr><th>Segment</th><th>Metric</th><th>Status</th></tr></thead>
        <tbody>{filtered.map(r => (
          <tr key={r.name}><td>{r.name}</td><td>{r.val}</td><td>{r.tag}</td></tr>
        ))}</tbody>
      </table>
    </div>
  );
}
