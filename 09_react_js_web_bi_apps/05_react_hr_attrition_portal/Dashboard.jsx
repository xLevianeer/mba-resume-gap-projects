import React, { useState } from "react";

const DATA = [
  {
    "name": "Sales",
    "val": 24,
    "tag": "% Share"
  },
  {
    "name": "Engineering",
    "val": 28,
    "tag": "% Share"
  },
  {
    "name": "Operations",
    "val": 26,
    "tag": "% Share"
  }
];

export default function Dashboard() {
  const [query, setQuery] = useState("");
  const filtered = DATA.filter(r => r.name.toLowerCase().includes(query.toLowerCase()));
  return (
    <div className="app">
      <header><h1>React People Analytics Attrition Portal</h1></header>
      <div className="kpis">
        <div className="card"><span>Headcount</span><strong>1,200</strong></div>
        <div className="card"><span>Turnover Cost</span><strong>High</strong></div>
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
