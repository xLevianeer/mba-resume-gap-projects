"""Generate master Resume-Skill-Gap Coverage Matrix README.md and interactive index.html (55 projects)."""
from pathlib import Path

BASE = Path(__file__).resolve().parent

TRACKS = [
    ("01_powerpoint_executive_decks", "Microsoft PowerPoint (.pptx)", "5 real boardroom-ready PowerPoint decks w/ KPI cards, charts & speaker notes"),
    ("02_r_rstudio_analytics", "R & RStudio (.R / .Rmd)", "glm/ROC, ETS/ARIMA, K-Means, Kaplan-Meier survival, ANOVA/TukeyHSD"),
    ("03_snowflake_data_warehousing", "Snowflake Data Warehousing", "Medallion RBAC, clustering/pruning, Streams+Tasks CDC, Time Travel, FinOps"),
    ("04_dbt_dimensional_modeling", "dbt (Data Build Tool)", "5 mini dbt projects w/ dbt_project.yml, staging/marts SQL, schema.yml tests"),
    ("05_aws_matillion_etl_pipelines", "AWS (S3, Lambda) & Matillion ETL", "5 compiled Python Lambda handlers + Matillion orchestration JSON specs"),
    ("06_3nf_stored_procs_acid", "3NF, Stored Procedures & ACID", "MySQL 8.0 PK/FK/CHECK, InnoDB FOR UPDATE/ROLLBACK, triggers, SCD2, DQ SP"),
    ("07_prisma_mcda_swot_research", "PRISMA 2020, MCDA & SWOT", "3 executed TOPSIS Excel/Python models + PRISMA flow + TOWS strategic matrix"),
    ("08_hr_people_analytics", "HR / People Analytics (EY Cert)", "Attrition cost, pay equity regression, recruiting SLA, burnout, headcount plan"),
    ("09_react_js_web_bi_apps", "React, HTML, CSS & JavaScript", "5 interactive Dashboard.jsx + styles.css + zero-build live HTML web apps"),
    ("10_agile_jira_cicd_qa_testing", "Git, Jira, Agile, CI/CD & QA", "Executed unittest DQ suite, GitHub Actions YAML, Jira sprint JSON, Git/UAT SOPs"),
    ("11_java_iot_arduino_analytics", "Java, C & Arduino C++ IoT", "Java LTV/EOQ engines, Arduino ultrasonic/cold-chain nodes, C stream filter"),
]


def main():
    md = [
        "# Resume Skill-Gap Portfolio — 55 Brand-New MBA Projects (11 Tracks × 5 Projects)",
        "",
        "Built strictly for skills on **Subrat Patra's resume** that were **not yet represented** in the existing `mba-analytics-portfolio/` (5 capstones) and `mba-skill-tracks/` (40 projects).",
        "",
        "**Combined Grand Total Across Your System:** **5 Capstones + 40 Core Skill Projects + 55 Resume-Gap Projects = 100 Portfolio Projects**!",
        "",
        "Open [`index.html`](index.html) in any browser to explore visually.",
        "",
        "| Track | Unused Resume Skill Covered | Projects | Highlights |",
        "|---|---|---:|---|",
    ]
    sections = []
    tot = 0
    for folder, label, desc in TRACKS:
        td = BASE / folder
        projs = sorted([p for p in td.iterdir() if p.is_dir()]) if td.exists() else []
        tot += len(projs)
        md.append(f"| [`{folder}/`]({folder}/) | **{label}** | {len(projs)} | {desc} |")
        cards = "".join(
            f"<div class='pcard'><h3>{p.name.replace('_',' ').title()}</h3><a href='{folder}/{p.name}/README.md'>Open README →</a></div>"
            for p in projs
        )
        sections.append(f"<section class='track'><h2>{label} <span class='cnt'>{len(projs)} projects</span></h2><p class='tdesc'>{desc}</p><div class='grid'>{cards}</div></section>")

    (BASE / "README.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    html = f"""<!DOCTYPE html><html lang='en'><head><meta charset='UTF-8'><meta name='viewport' content='width=device-width,initial-scale=1.0'>
<title>Resume Skill-Gap Projects — {tot} Projects (11 Skills × 5)</title>
<style>
  body{{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;background:#F4F7FA;color:#1E293B;margin:0}}
  header{{background:linear-gradient(135deg,#0F2942,#163B5C);color:#fff;padding:28px 36px}}
  .eyebrow{{color:#7DD3C8;font-size:12px;font-weight:700;letter-spacing:1.3px;text-transform:uppercase}}
  header h1{{margin:4px 0 6px;font-size:26px}} header p{{margin:0;color:#CBD5E1;font-size:14px}}
  main{{max-width:1280px;margin:24px auto;padding:0 24px 48px}}
  .track{{background:#fff;border:1px solid #E2E8F0;border-radius:10px;padding:18px 22px;margin-bottom:18px}}
  .track h2{{margin:0 0 4px;font-size:17px;color:#0F2942}}
  .cnt{{background:#CCFBF1;color:#115E59;font-size:11px;padding:2px 8px;border-radius:999px;margin-left:8px}}
  .tdesc{{margin:0 0 12px;font-size:12.5px;color:#64748B}}
  .grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px}}
  .pcard{{background:#F8FAFC;border:1px solid #E2E8F0;border-top:3px solid #0E8A7D;border-radius:8px;padding:12px 14px}}
  .pcard h3{{margin:0 0 8px;font-size:13px;color:#0F2942}}
  .pcard a{{font-size:12px;font-weight:600;color:#0E8A7D;text-decoration:none}}
</style></head><body>
<header><div class='eyebrow'>Subrat Patra · Complete Resume Skill Coverage</div>
<h1>{tot} Resume-Gap MBA Projects (11 Remaining Skills × 5 Each)</h1>
<p>Completes 100% coverage of every technical, cloud, research, BI, and software skill on your resume — now 100 total projects across 3 clean folders.</p></header>
<main>{''.join(sections)}</main></body></html>"""
    (BASE / "index.html").write_text(html, encoding="utf-8")
    print(f"MASTER GAP INDEX GENERATED: {tot} projects across {len(TRACKS)} skill tracks!")


if __name__ == "__main__":
    main()
