import React, { useState } from "react";

const DATA = [
  {
    "name": "0% Discount",
    "val": 29.0,
    "tag": "Margin %"
  },
  {
    "name": "11-20% Disc",
    "val": 12.1,
    "tag": "Margin %"
  },
  {
    "name": ">40% Disc",
    "val": -85.0,
    "tag": "Loss"
  }
];

export default function Dashboard() {
  const [query, setQuery] = useState("");
  const filtered = DATA.filter(r => r.name.toLowerCase().includes(query.toLowerCase()));
  return (
    <div className="app">
      <header><h1>React Retail Discount-Cap Margin Explorer</h1></header>
      <div className="kpis">
        <div className="card"><span>4-Yr Sales</span><strong>$1.10M</strong></div>
        <div className="card"><span>20% Cap Lift</span><strong>+$93.9K</strong></div>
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
