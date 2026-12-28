import React, { useState } from "react";

const DATA = [
  {
    "name": "MTM + E-Check",
    "val": 77316,
    "tag": "High Risk"
  },
  {
    "name": "MTM + Bank",
    "val": 15152,
    "tag": "Watch"
  },
  {
    "name": "1-Yr + E-Check",
    "val": 5827,
    "tag": "Low"
  }
];

export default function Dashboard() {
  const [query, setQuery] = useState("");
  const filtered = DATA.filter(r => r.name.toLowerCase().includes(query.toLowerCase()));
  return (
    <div className="app">
      <header><h1>React SaaS NRR & Churn Filter Dashboard</h1></header>
      <div className="kpis">
        <div className="card"><span>ARR</span><strong>$3.80M</strong></div>
        <div className="card"><span>Logo Churn</span><strong>26.5%</strong></div>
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
