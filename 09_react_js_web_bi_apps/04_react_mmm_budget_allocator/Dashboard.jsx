import React, { useState } from "react";

const DATA = [
  {
    "name": "Radio",
    "val": 149,
    "tag": "1.49x mROI"
  },
  {
    "name": "TV",
    "val": 40,
    "tag": "0.40x mROI"
  },
  {
    "name": "Newspaper",
    "val": 0,
    "tag": "0.00x mROI"
  }
];

export default function Dashboard() {
  const [query, setQuery] = useState("");
  const filtered = DATA.filter(r => r.name.toLowerCase().includes(query.toLowerCase()));
  return (
    <div className="app">
      <header><h1>React Marketing Budget Mix Visualizer</h1></header>
      <div className="kpis">
        <div className="card"><span>MMM R²</span><strong>0.887</strong></div>
        <div className="card"><span>Flat-Budget Lift</span><strong>+7.6%</strong></div>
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
