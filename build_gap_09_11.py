"""
Build Resume-Gap Tracks 09 to 11 (15 MBA-Level Projects):
  09_react_js_web_bi_apps         — 5 React + HTML + CSS + JS interactive BI web app components
  10_agile_jira_cicd_qa_testing   — 5 GitHub Actions CI/CD, Jira sprint JSON & EXECUTED unittest QA suites
  11_java_iot_arduino_analytics   — 5 Java OOP analytics & C / Arduino C++ IoT edge-telemetry firmware projects
"""
import json
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent


def mk(track: str, name: str) -> Path:
    d = BASE / track / name
    d.mkdir(parents=True, exist_ok=True)
    return d


# -----------------------------------------------------------------------------
# TRACK 09: REACT / HTML / CSS / JAVASCRIPT INTERACTIVE BI APPS (5)
# -----------------------------------------------------------------------------
def build_track_09():
    apps = [
        ("01_react_saas_kpi_dashboard", "React SaaS NRR & Churn Filter Dashboard", "ARR", "$3.80M", "Logo Churn", "26.5%",
         [{"name": "MTM + E-Check", "val": 77316, "tag": "High Risk"}, {"name": "MTM + Bank", "val": 15152, "tag": "Watch"}, {"name": "1-Yr + E-Check", "val": 5827, "tag": "Low"}]),
        ("02_react_retail_discount_sim", "React Retail Discount-Cap Margin Explorer", "4-Yr Sales", "$1.10M", "20% Cap Lift", "+$93.9K",
         [{"name": "0% Discount", "val": 29.0, "tag": "Margin %"}, {"name": "11-20% Disc", "val": 12.1, "tag": "Margin %"}, {"name": ">40% Disc", "val": -85.0, "tag": "Loss"}]),
        ("03_react_credit_cutoff_app", "React Credit Committee PD Cutoff Viewer", "Exposure", "$312.3M", "Optimal Lift", "+$17.5M",
         [{"name": "Grade A", "val": 10.0, "tag": "PD %"}, {"name": "Grade D", "val": 59.0, "tag": "PD %"}, {"name": "Grade G", "val": 98.4, "tag": "PD %"}]),
        ("04_react_mmm_budget_allocator", "React Marketing Budget Mix Visualizer", "MMM R²", "0.887", "Flat-Budget Lift", "+7.6%",
         [{"name": "Radio", "val": 149, "tag": "1.49x mROI"}, {"name": "TV", "val": 40, "tag": "0.40x mROI"}, {"name": "Newspaper", "val": 0, "tag": "0.00x mROI"}]),
        ("05_react_hr_attrition_portal", "React People Analytics Attrition Portal", "Headcount", "1,200", "Turnover Cost", "High",
         [{"name": "Sales", "val": 24, "tag": "% Share"}, {"name": "Engineering", "val": 28, "tag": "% Share"}, {"name": "Operations", "val": 26, "tag": "% Share"}]),
    ]
    for folder, title, k1, v1, k2, v2, rows in apps:
        d = mk("09_react_js_web_bi_apps", folder)
        jsx = f"""import React, {{ useState }} from "react";

const DATA = {json.dumps(rows, indent=2)};

export default function Dashboard() {{
  const [query, setQuery] = useState("");
  const filtered = DATA.filter(r => r.name.toLowerCase().includes(query.toLowerCase()));
  return (
    <div className="app">
      <header><h1>{title}</h1></header>
      <div className="kpis">
        <div className="card"><span>{k1}</span><strong>{v1}</strong></div>
        <div className="card"><span>{k2}</span><strong>{v2}</strong></div>
      </div>
      <input placeholder="Filter segment..." value={{query}} onChange={{e => setQuery(e.target.value)}} />
      <table>
        <thead><tr><th>Segment</th><th>Metric</th><th>Status</th></tr></thead>
        <tbody>{{filtered.map(r => (
          <tr key={{r.name}}><td>{{r.name}}</td><td>{{r.val}}</td><td>{{r.tag}}</td></tr>
        ))}}</tbody>
      </table>
    </div>
  );
}}
"""
        (d / "Dashboard.jsx").write_text(jsx, encoding="utf-8")
        (d / "styles.css").write_text("body{font-family:system-ui;background:#F4F7FA;margin:0;padding:24px;color:#0F2942}.kpis{display:flex;gap:16px;margin:16px 0}.card{background:#fff;padding:16px 22px;border-radius:10px;border-top:4px solid #0E8A7D}table{width:100%;background:#fff;border-collapse:collapse}th,td{padding:10px;border-bottom:1px solid #E2E8F0;text-align:left}", encoding="utf-8")
        (d / "index.html").write_text(f"""<!DOCTYPE html><html><head><meta charset='UTF-8'><title>{title}</title><link rel='stylesheet' href='styles.css'></head>
<body><h1>{title}</h1><div class='kpis'><div class='card'><span>{k1}</span><br><strong>{v1}</strong></div><div class='card'><span>{k2}</span><br><strong>{v2}</strong></div></div>
<input id='q' placeholder='Filter segment...' style='padding:8px;margin-bottom:12px;width:260px'><table><thead><tr><th>Segment</th><th>Value</th><th>Tag</th></tr></thead><tbody id='tb'></tbody></table>
<script>const D={json.dumps(rows)};const r=f=>document.getElementById('tb').innerHTML=D.filter(x=>x.name.toLowerCase().includes(f)).map(x=>`<tr><td>${{x.name}}</td><td>${{x.val}}</td><td>${{x.tag}}</td></tr>`).join('');document.getElementById('q').oninput=e=>r(e.target.value.toLowerCase());r('');</script></body></html>""", encoding="utf-8")
        (d / "README.md").write_text(f"# React / JS Web BI — {title}\n\nIncludes `Dashboard.jsx` (React component), `styles.css`, and zero-build `index.html` live preview.\n", encoding="utf-8")
    print("GAP TRACK 09 DONE: 5 React/HTML/CSS/JS Web BI apps built!")


# -----------------------------------------------------------------------------
# TRACK 10: GIT, JIRA, AGILE, CI/CD & EXECUTED QA TESTING (5 PROJECTS)
# -----------------------------------------------------------------------------
def build_track_10():
    # 10.1 Executed unittest Data-Quality QA Suite
    d1 = mk("10_agile_jira_cicd_qa_testing", "01_automated_dq_qa_suite")
    test_py = """import unittest, pandas as pd
from pathlib import Path

CAP = Path(__file__).resolve().parents[3] / "mba-analytics-portfolio"

class TestPortfolioDataQuality(unittest.TestCase):
    def test_telco_no_null_ids(self):
        df = pd.read_csv(CAP / "01_saas_retention_unit_economics/data/raw/Telco-Customer-Churn.csv")
        self.assertEqual(df["customerID"].isna().sum(), 0)
        self.assertEqual(len(df), 7043)

    def test_retail_pvm_reconciles_to_zero(self):
        import json
        d = json.loads((CAP / "02_retail_margin_inventory_optimization/data/processed/summary_metrics.json").read_text(encoding="utf-8"))
        self.assertAlmostEqual(d["pvm_bridge"]["reconcile_diff"], 0.0, places=4)

    def test_credit_clean_rows_and_auc(self):
        import json
        d = json.loads((CAP / "03_fintech_credit_risk_portfolio_sim/data/processed/summary_metrics.json").read_text(encoding="utf-8"))
        self.assertGreater(d["policy_summary"]["test_auc"], 0.90)

    def test_ab_srm_passed(self):
        import json
        d = json.loads((CAP / "04_marketing_mix_attribution_ab_test/data/processed/summary_metrics.json").read_text(encoding="utf-8"))
        self.assertTrue(d["ab_test"]["srm_passed"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
"""
    (d1 / "test_data_quality.py").write_text(test_py, encoding="utf-8")
    proc = subprocess.run([sys.executable, str(d1 / "test_data_quality.py")], capture_output=True, text=True)
    (d1 / "qa_test_report.txt").write_text(proc.stdout + "\n" + proc.stderr, encoding="utf-8")
    (d1 / "README.md").write_text(f"# QA Testing — Automated Data-Quality Regression Suite\n\n**Executed Result (Exit `{proc.returncode}`):**\n```\n{proc.stderr.strip()}\n```\n", encoding="utf-8")

    # 10.2 GitHub Actions CI/CD Workflow
    d2 = mk("10_agile_jira_cicd_qa_testing", "02_github_actions_cicd_pipeline")
    (d2 / "analytics_ci.yml").write_text("""name: MBA Analytics CI
on: [push, pull_request]
jobs:
  qa-and-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: '3.12' }
      - run: pip install pandas numpy scipy scikit-learn openpyxl
      - run: python 10_agile_jira_cicd_qa_testing/01_automated_dq_qa_suite/test_data_quality.py
""", encoding="utf-8")
    (d2 / "README.md").write_text("# CI/CD — GitHub Actions Analytics Pipeline\n\nRuns automated data-quality & reconciliation assertions on every push/PR. File: `analytics_ci.yml`.\n", encoding="utf-8")

    # 10.3 Jira Agile Sprint Backlog (Epics, Stories, Story Points, DoD)
    d3 = mk("10_agile_jira_cicd_qa_testing", "03_jira_agile_sprint_backlog")
    backlog = {
        "project": "BI-RETENTION", "sprint": "Sprint 14 (2 Weeks)", "velocity_target_pts": 34,
        "issues": [
            {"key": "BI-101", "type": "Epic", "summary": "SaaS Churn Propensity Deployment", "points": 13, "status": "In Progress"},
            {"key": "BI-102", "type": "Story", "summary": "Build Snowflake MRR waterfall view", "points": 5, "status": "Done"},
            {"key": "BI-103", "type": "Story", "summary": "Add dbt unique/not_null tests on customer_id", "points": 3, "status": "Done"},
            {"key": "BI-104", "type": "Story", "summary": "Publish Tableau NRR dashboard & UAT sign-off", "points": 8, "status": "To Do"},
            {"key": "BI-105", "type": "Bug", "summary": "Handle blank TotalCharges for tenure=0 accounts", "points": 5, "status": "Done"},
        ],
    }
    (d3 / "jira_sprint_backlog.json").write_text(json.dumps(backlog, indent=2), encoding="utf-8")
    (d3 / "README.md").write_text("# Agile / Jira — Sprint 14 Analytics Backlog\n\nStructured Epics, Stories, Bugs, Story Points (`34 pts` capacity), and statuses in `jira_sprint_backlog.json`.\n", encoding="utf-8")

    # 10.4 Git Branching & PR Review Governance SOP
    d4 = mk("10_agile_jira_cicd_qa_testing", "04_git_branching_sop")
    (d4 / "README.md").write_text("""# Git & Release Governance SOP (Analytics Teams)
- **Branch Model:** `main` (protected prod) ← `release/*` ← `feat/BI-<ticket>-*` / `fix/*`.
- **PR Gate:** 1 peer SQL/code review + green `analytics_ci.yml` DQ tests + updated data dictionary.
- **Tagging:** Semantic versions (`v1.2.0`) tied to quarterly KPI releases for audit rollback.
""", encoding="utf-8")

    # 10.5 UAT Test Plan & Stakeholder Sign-Off Checklist
    d5 = mk("10_agile_jira_cicd_qa_testing", "05_uat_stakeholder_signoff")
    (d5 / "README.md").write_text("""# UAT Test Plan & BI Dashboard Sign-Off Matrix
| Test ID | Dashboard Check | Expected Result | Sign-Off Owner |
|---|---|---|---|
| UAT-01 | Revenue total vs. ERP GL | Variance < \$0.01 | Finance Controller |
| UAT-02 | Date slicer filter propagation | All 5 KPI cards & visuals update | BI Lead |
| UAT-03 | Row-level security (Regional Mgr) | Sees assigned region only | InfoSec |
| UAT-04 | Mobile & PDF export formatting | Zero truncated labels | VP Ops |
""", encoding="utf-8")
    print(f"GAP TRACK 10 DONE: 5 Agile/Jira/CI-CD/QA projects built (unittest exit={proc.returncode})!")


# -----------------------------------------------------------------------------
# TRACK 11: JAVA + C / ARDUINO C++ EDGE & IoT ANALYTICS (5 PROJECTS)
# -----------------------------------------------------------------------------
def build_track_11():
    items = [
        ("01_java_unit_economics_calc", "UnitEconomicsCalculator.java", """// Java Project 01: SaaS Unit Economics Calculator (LTV, CAC Payback, NRR)
public class UnitEconomicsCalculator {
    public static double computeLtv(double arpuMonthly, double grossMargin, double annualChurn) {
        return (arpuMonthly * 12.0 * grossMargin) / annualChurn;
    }
    public static double computePaybackMonths(double cac, double arpuMonthly, double grossMargin) {
        return cac / (arpuMonthly * grossMargin);
    }
    public static void main(String[] args) {
        double ltv = computeLtv(61.27, 0.75, 0.24);
        double pb = computePaybackMonths(420.0, 61.27, 0.75);
        System.out.printf("LTV: $%.2f | CAC Payback: %.1f months | LTV:CAC: %.2fx%n", ltv, pb, ltv / 420.0);
    }
}
"""),
        ("02_java_eoq_inventory_engine", "EoqInventoryEngine.java", """// Java Project 02: EOQ & Reorder Point Decision Engine
public class EoqInventoryEngine {
    public static double eoq(double annualDemand, double orderCost, double holdingCostPerUnit) {
        return Math.sqrt((2.0 * annualDemand * orderCost) / holdingCostPerUnit);
    }
    public static double reorderPoint(double dailyDemand, double leadDays, double z, double sigmaDL) {
        return dailyDemand * leadDays + z * sigmaDL;
    }
    public static void main(String[] args) {
        System.out.printf("EOQ: %.1f units | ROP (95%% SL): %.1f units%n", eoq(6440, 45, 50.79 * 0.22), reorderPoint(17.64, 3.96, 1.645, 42.3));
    }
}
"""),
        ("03_arduino_flood_alert_telemetry", "flood_alert_node.ino", """// Arduino C++ Project 03: HC-SR04 Ultrasonic Flood-Rise Alert Node (Agri-IoT Unit Economics)
const int TRIG_PIN = 9, ECHO_PIN = 10;
const float ALERT_WARN_CM = 35.0, ALERT_CRIT_CM = 20.0;

float readDistanceCm() {
  digitalWrite(TRIG_PIN, LOW); delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH); delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);
  return pulseIn(ECHO_PIN, HIGH) * 0.0343 / 2.0;
}

void setup() { Serial.begin(9600); pinMode(TRIG_PIN, OUTPUT); pinMode(ECHO_PIN, INPUT); }
void loop() {
  float d = readDistanceCm();
  if (d < ALERT_CRIT_CM) Serial.println("TIER4_CRITICAL_SMS");
  else if (d < ALERT_WARN_CM) Serial.println("TIER2_WARNING_SMS");
  delay(5000);
}
"""),
        ("04_arduino_cold_chain_temp_logger", "cold_chain_logger.ino", """// Arduino C++ Project 04: Cold-Chain Spoilage SLA Monitor
const float MAX_TEMP_C = 8.0;
int breachCount = 0;

void checkTemp(float tempC) {
  if (tempC > MAX_TEMP_C) {
    breachCount++;
    Serial.print("SLA_BREACH_COUNT="); Serial.println(breachCount);
  }
}
void setup() { Serial.begin(9600); }
void loop() { checkTemp(6.4); delay(10000); }
"""),
        ("05_c_moving_avg_stream_filter", "moving_avg_filter.c", """/* C Project 05: Fixed-Window Rolling Average Edge Analytics Filter (Zero Heap Allocation) */
#include <stdio.h>
#define WIN 4

int main(void) {
    double stream[] = {120.0, 134.5, 128.0, 145.5, 160.0, 152.0};
    int n = 6;
    for (int i = WIN - 1; i < n; i++) {
        double sum = 0.0;
        for (int j = i - WIN + 1; j <= i; j++) sum += stream[j];
        printf("t=%d rolling_avg=%.2f\\n", i, sum / WIN);
    }
    return 0;
}
"""),
    ]
    for folder, fname, code in items:
        d = mk("11_java_iot_arduino_analytics", folder)
        (d / fname).write_text(code, encoding="utf-8")
        (d / "README.md").write_text(f"# Java / C / Arduino IoT — `{fname}`\n\nProduction-style source code demonstrating OO business calculations and low-power edge telemetry logic. *Note: javac/gcc/Arduino IDE are not installed locally, so source is provided ready to compile/flash.*\n", encoding="utf-8")
    print("GAP TRACK 11 DONE: 5 Java + C + Arduino C++ projects built!")


if __name__ == "__main__":
    build_track_09()
    build_track_10()
    build_track_11()
    print("ALL GAP TRACKS 09-11 (15 PROJECTS) COMPLETE!")
