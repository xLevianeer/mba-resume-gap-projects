"""
Build Resume-Gap Tracks 01 to 04 (20 MBA-Level Projects):
  01_powerpoint_executive_decks   — 5 REAL .pptx board decks (python-pptx) with embedded charts & speaker notes
  02_r_rstudio_analytics          — 5 REAL .R scripts + .Rmd RMarkdown templates (dplyr, ggplot2, forecast, cluster)
  03_snowflake_data_warehousing   — 5 REAL Snowflake SQL warehousing, clustering, Streams/Tasks & FinOps scripts
  04_dbt_dimensional_modeling     — 5 REAL dbt mini-projects (dbt_project.yml, staging/marts SQL, schema.yml tests, lineage)
"""
from pathlib import Path
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

BASE = Path(__file__).resolve().parent
CAP = BASE.parent / "mba-analytics-portfolio"
NAVY_RGB = RGBColor(0x0F, 0x29, 0x42)
TEAL_RGB = RGBColor(0x0E, 0x8A, 0x7D)
CORAL_RGB = RGBColor(0xD9, 0x53, 0x4F)
SLATE_RGB = RGBColor(0x47, 0x55, 0x69)
LIGHT_BG = RGBColor(0xF4, 0xF7, 0xFA)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)


def mk(track: str, name: str) -> Path:
    d = BASE / track / name
    d.mkdir(parents=True, exist_ok=True)
    return d


# -----------------------------------------------------------------------------
# TRACK 01: MICROSOFT POWERPOINT EXECUTIVE DECKS (5 REAL .pptx FILES)
# -----------------------------------------------------------------------------
def make_deck(out_pptx: Path, eyebrow: str, title: str, subtitle: str, kpis: list[tuple[str, str]],
              bullets: list[str], rec_rows: list[list[str]], chart_path: Path | None, notes: str):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # Slide 1: Executive Title Slide
    s1 = prs.slides.add_slide(blank)
    bg = s1.shapes.add_shape(1, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid(); bg.fill.fore_color.rgb = NAVY_RGB; bg.line.fill.background()
    accent = s1.shapes.add_shape(1, Inches(0.8), Inches(2.0), Inches(1.4), Inches(0.1))
    accent.fill.solid(); accent.fill.fore_color.rgb = TEAL_RGB; accent.line.fill.background()

    tb = s1.shapes.add_textbox(Inches(0.8), Inches(2.25), Inches(11.5), Inches(0.5))
    tf = tb.text_frame; p = tf.paragraphs[0]; p.text = eyebrow.upper()
    p.font.size = Pt(13); p.font.bold = True; p.font.color.rgb = RGBColor(0x7D, 0xD3, 0xC8)

    tb2 = s1.shapes.add_textbox(Inches(0.8), Inches(2.75), Inches(11.5), Inches(1.6))
    tf2 = tb2.text_frame; tf2.word_wrap = True; p2 = tf2.paragraphs[0]; p2.text = title
    p2.font.size = Pt(38); p2.font.bold = True; p2.font.color.rgb = WHITE

    tb3 = s1.shapes.add_textbox(Inches(0.8), Inches(4.55), Inches(10.5), Inches(1.0))
    tf3 = tb3.text_frame; tf3.word_wrap = True; p3 = tf3.paragraphs[0]; p3.text = subtitle
    p3.font.size = Pt(17); p3.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)

    tb4 = s1.shapes.add_textbox(Inches(0.8), Inches(6.5), Inches(10), Inches(0.4))
    p4 = tb4.text_frame.paragraphs[0]; p4.text = "Subrat Patra | MBA Business Analytics Portfolio | December 2026"
    p4.font.size = Pt(12); p4.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)

    # Slide 2: Executive KPIs & Key Findings
    s2 = prs.slides.add_slide(blank)
    hdr = s2.shapes.add_shape(1, 0, 0, prs.slide_width, Inches(0.95))
    hdr.fill.solid(); hdr.fill.fore_color.rgb = NAVY_RGB; hdr.line.fill.background()
    hp = s2.shapes.add_textbox(Inches(0.6), Inches(0.22), Inches(12), Inches(0.5)).text_frame.paragraphs[0]
    hp.text = "Executive Summary & Key Diagnostic Metrics"; hp.font.size = Pt(22); hp.font.bold = True; hp.font.color.rgb = WHITE

    card_w = Inches(2.85)
    for idx, (lbl, val) in enumerate(kpis[:4]):
        left = Inches(0.6 + idx * 3.08)
        box = s2.shapes.add_shape(1, left, Inches(1.3), card_w, Inches(1.45))
        box.fill.solid(); box.fill.fore_color.rgb = LIGHT_BG
        box.line.color.rgb = TEAL_RGB; box.line.width = Pt(1.5)
        tf_c = box.text_frame; tf_c.word_wrap = True
        pc1 = tf_c.paragraphs[0]; pc1.text = lbl.upper(); pc1.font.size = Pt(10.5); pc1.font.bold = True; pc1.font.color.rgb = SLATE_RGB
        pc1.alignment = PP_ALIGN.CENTER
        pc2 = tf_c.add_paragraph(); pc2.text = val; pc2.font.size = Pt(27); pc2.font.bold = True; pc2.font.color.rgb = NAVY_RGB
        pc2.alignment = PP_ALIGN.CENTER

    blt = s2.shapes.add_textbox(Inches(0.6), Inches(3.15), Inches(12.0), Inches(3.6)).text_frame
    blt.word_wrap = True
    p0 = blt.paragraphs[0]; p0.text = "Key Analytical Takeaways"; p0.font.size = Pt(16); p0.font.bold = True; p0.font.color.rgb = TEAL_RGB
    for b in bullets:
        pb = blt.add_paragraph(); pb.text = f"•  {b}"; pb.font.size = Pt(14); pb.font.color.rgb = NAVY_RGB
        pb.space_before = Pt(10)

    # Slide 3: Visual Evidence Slide
    s3 = prs.slides.add_slide(blank)
    hdr3 = s3.shapes.add_shape(1, 0, 0, prs.slide_width, Inches(0.95))
    hdr3.fill.solid(); hdr3.fill.fore_color.rgb = NAVY_RGB; hdr3.line.fill.background()
    hp3 = s3.shapes.add_textbox(Inches(0.6), Inches(0.22), Inches(12), Inches(0.5)).text_frame.paragraphs[0]
    hp3.text = "Quantitative Evidence & Trade-Off Visualization"; hp3.font.size = Pt(22); hp3.font.bold = True; hp3.font.color.rgb = WHITE
    if chart_path and chart_path.exists():
        s3.shapes.add_picture(str(chart_path), Inches(0.75), Inches(1.25), width=Inches(11.8))

    # Slide 4: Action Plan Table + Speaker Notes
    s4 = prs.slides.add_slide(blank)
    hdr4 = s4.shapes.add_shape(1, 0, 0, prs.slide_width, Inches(0.95))
    hdr4.fill.solid(); hdr4.fill.fore_color.rgb = NAVY_RGB; hdr4.line.fill.background()
    hp4 = s4.shapes.add_textbox(Inches(0.6), Inches(0.22), Inches(12), Inches(0.5)).text_frame.paragraphs[0]
    hp4.text = "Recommended 90-Day Action Plan & Expected Impact"; hp4.font.size = Pt(22); hp4.font.bold = True; hp4.font.color.rgb = WHITE

    rows_n = len(rec_rows)
    cols_n = len(rec_rows[0])
    tbl = s4.shapes.add_table(rows_n, cols_n, Inches(0.6), Inches(1.45), Inches(12.1), Inches(4.2)).table
    for r_i, r_vals in enumerate(rec_rows):
        for c_i, val in enumerate(r_vals):
            cell = tbl.cell(r_i, c_i)
            cell.text = val
            p = cell.text_frame.paragraphs[0]
            p.font.size = Pt(12 if r_i > 0 else 12.5)
            p.font.bold = (r_i == 0)
            p.font.color.rgb = WHITE if r_i == 0 else NAVY_RGB
            cell.fill.solid()
            cell.fill.fore_color.rgb = NAVY_RGB if r_i == 0 else (LIGHT_BG if r_i % 2 == 1 else WHITE)

    s4.notes_slide.notes_text_frame.text = notes
    prs.save(out_pptx)


def build_track_01():
    decks = [
        ("01_board_saas_retention_deck", "Board Strategy Deck · SaaS",
         "Protecting $3.80M Active ARR via Profit-Optimal Retention",
         "Why replacing blanket discounting with a 0.42 Gradient Boosting cutoff swings value by +$316K/yr.",
         [("Active ARR", "$3.80M"), ("Logo / Rev Churn", "26.5% / 30.5%"), ("Best Model AUC", "0.8471"), ("Optimal Net Gain", "+$134.7K/yr")],
         ["Month-to-month contracts drive 86.9% of all churned MRR; MTM + Electronic check alone drives 55.6% ($77.3K/mo).",
          "Early-life M1–M6 onboarding hazard peaks at 53.3% churn ($598.8K annualized ARR lost).",
          "Blanket retention discounts destroy -$181.6K/yr in gross profit; targeted 0.42 cutoff returns 92.4% ROI across 616 flagged accounts."],
         [["Phase", "Owner", "Action", "KPI / Target"],
          ["Days 1–30", "CS & RevOps", "90/10 holdout test of 20%/6-mo offer on 616 scored accounts", "Validate >=35% save rate"],
          ["Days 15–60", "Payments", "Offer $10 credit to migrate E-check users to auto-pay", "Cut segment churn <38%"],
          ["Days 30–90", "Onboarding", "High-touch M1–M6 sprint + add-on security bundle", "Reduce M1–M6 hazard >=6 pp"]],
         CAP / "01_saas_retention_unit_economics/visuals/05_profit_threshold_curve.png",
         "Emphasize the shift from ML accuracy to profit-weighted threshold selection during board Q&A."),
        ("02_cfo_retail_margin_deck", "CFO Margin Review · Retail",
         "Reversing Gross Margin Erosion: 20% Discount-Cap Proposal",
         "Exact FY14–FY15 PVM profit reconciliation across 1,729 SKUs ($1.10M sales).",
         [("4-Yr Sales", "$1.10M"), ("FY15 Margin", "12.50%"), ("Over-40% Disc Loss", "-$51.5K"), ("20% Cap Lift", "+$93.9K")],
         ["100% of orders discounted >40% lose money (-85.0% margin); 92% of 21–30% lines are unprofitable.",
          "FY14->FY15 profit rose $41.8K->$44.7K only because volume (+$12.1K) masked discounting (-$4.4K) & cost (-$6.0K).",
          "Ridge ML demand forecasting cuts WAPE to 12.3% (82% lower implied error cost vs. Seasonal Naive)."],
         [["Phase", "Owner", "Action", "Expected Impact"],
          ["Days 1–30", "Sales Ops", "Hard ERP approval gate for discounts >20%", "+$93.9K profit (+811 bps)"],
          ["Days 15–60", "Merchandising", "Re-cost / delist bottom Tables (-$9.4K) & Bookcases (-$2.0K)", "Stop chronic red lines"],
          ["Days 30–90", "Supply Chain", "Deploy Ridge ML forecast + ABC–XYZ service-level buffers", "12.3% WAPE, EOQ=228"]],
         CAP / "02_retail_margin_inventory_optimization/visuals/02_discount_margin_erosion.png",
         "Be ready to defend the conservative -1.2 demand elasticity assumption on the 20% cap slide."),
        ("03_credit_committee_risk_deck", "Credit Committee · Fintech",
         "Underwriting Tightening & Recession Capital Buffer ($312.3M Book)",
         "Calibrated Gradient Boosting PD modeling (0.931 AUC) & 10,000-trial Monte Carlo VaR.",
         [("Loan Exposure", "$312.3M"), ("Default Rate", "21.82%"), ("GB Test AUC", "0.9306"), ("Profit Swing", "+$17.49M")],
         ["Grades D–G default at 59%–98% despite APRs of only 15%–20%, creating deeply negative net spreads.",
          "Default rates jump 3x above 30% Loan-to-Income (20.9% -> 61.8%+).",
          "Under a severe 2.25x PD downturn shock, 95% VaR is -$11.73M requiring an explicit capital buffer."],
         [["Phase", "Owner", "Action", "Target"],
          ["Immediate", "Underwriting", "Enforce PD <= 0.07 approval cutoff (49.5% volume)", "-$14.5M -> +$3.0M"],
          ["Days 15–45", "Pricing", "Pause/reprice Grade D–G originations by +400–800 bps", "Eliminate neg spread"],
          ["Days 30–90", "Treasury", "Ring-fence $12M–$16M downturn capital buffer", "Survive 2.25x PD shock"]],
         CAP / "03_fintech_credit_risk_portfolio_sim/visuals/05_monte_carlo_stress_test.png",
         "Highlight calibration (Brier = 0.0594) and correlated LGD wrong-way downturn risk."),
        ("04_cmo_mmm_experiment_deck", "CMO Growth Deck · Marketing",
         "Media Mix Reallocation (+7.6% Lift) & A/B Kill Decision",
         "Disciplined experimentation across 290,584 clean users paired with Adstock + Hill MMM.",
         [("Clean A/B Users", "290,584"), ("A/B Lift", "-0.16 pp"), ("MMM R²", "0.887"), ("Flat-Budget Lift", "+7.61%")],
         ["Landing page test passed SRM (p=0.947) with no significant lift (p=0.190) — DO NOT SHIP.",
          "Newspaper shows 0.00x marginal ROI vs. Radio at 1.49x marginal ROI at current spend.",
          "Shifting -35% Newspaper to +35% Radio generates +$2.36M incremental contribution over 200 periods."],
         [["Phase", "Owner", "Action", "Expected Impact"],
          ["Immediate", "Product", "Kill new_page redesign; save engineering rollout cost", "Avoid -0.16 pp risk"],
          ["Q1 Media", "Growth", "Cut Newspaper -35%, reallocate directly to Radio +35%", "+7.61% sales lift"],
          ["Q2 Test", "Analytics", "Run geo-holdout test to causally validate Radio mROI", "Lock MMM calibration"]],
         CAP / "04_marketing_mix_attribution_ab_test/visuals/04_mmm_budget_reallocation.png",
         "Explain why disciplined kill-decisions protect both revenue and engineering bandwidth."),
        ("05_cx_ai_voc_automation_deck", "VP CX Briefing · AI Operations",
         "Proactive CX Automation Roadmap ($298.6K Deflection Savings)",
         "Human-validated NLP triage across 14,640 airline complaints & zero-hallucination alerting.",
         [("Tweets Analyzed", "14,640"), ("Sentiment Acc", "78.5%"), ("$ Exposure", "$933.5K"), ("Savings Target", "$298.6K")],
         ["Handle-stripped NLP avoids airline-name shortcuts: 78.5% sentiment / 72.4% theme accuracy vs. gold labels.",
          "Automated z-score detector caught 3 real Feb 2015 weather spikes (Delta +2.12σ, US Airways +2.08σ).",
          "Ranking by unit cost-to-serve reshuffles engineering priorities vs. raw complaint counts."],
         [["Phase", "Owner", "Action", "Expected Impact"],
          ["Days 1–30", "Ops Tech", "Enable automated SMS delay waiver & self-rebook link", "35% cancel deflection"],
          ["Days 15–60", "Baggage", "Launch bag-tag live tracking + photo claim portal", "30% lost-bag deflection"],
          ["Days 30–90", "Analytics", "Deploy daily z>=1.8σ Slack alert with SQL-cited brief", "Zero hallucinated KPIs"]],
         CAP / "05_ai_voc_cost_to_serve_analytics/visuals/01_volume_vs_dollars_at_risk.png",
         "Remind leadership that every metric in the automated brief comes deterministically from SQL."),
    ]
    for folder, ey, ti, sub, kpis, blts, tbl, ch, note in decks:
        d = mk("01_powerpoint_executive_decks", folder)
        pptx_path = d / f"{folder}.pptx"
        make_deck(pptx_path, ey, ti, sub, kpis, blts, tbl, ch, note)
        (d / "README.md").write_text(f"# PowerPoint Deck — {ti}\n\n**4-slide boardroom-ready `.pptx`** with dark-navy title slide, KPI cards, embedded high-res chart, 90-day action table, and presenter speaker notes.\n\nFile: `{pptx_path.name}`\n", encoding="utf-8")
    print("GAP TRACK 01 DONE: 5 real .pptx PowerPoint executive decks built!")


# -----------------------------------------------------------------------------
# TRACK 02: R & RSTUDIO ADVANCED ANALYTICS (5 .R + .Rmd PROJECTS)
# -----------------------------------------------------------------------------
def build_track_02():
    projects = [
        ("01_r_logistic_churn_roc", "Churn Logistic Regression & ROC in R", "glm(), pROC, ggplot2",
         """# R Project 01 — Subscription Churn Logistic Regression & ROC (RStudio Ready)
# Required packages: tidyverse, caret, pROC
library(tidyverse); library(caret); library(pROC)

df <- read_csv("../../../mba-analytics-portfolio/01_saas_retention_unit_economics/data/raw/Telco-Customer-Churn.csv") %>%
  mutate(TotalCharges = replace_na(as.numeric(TotalCharges), 0),
         ChurnFlag = factor(ifelse(Churn == "Yes", "Yes", "No"), levels = c("No", "Yes")))

set.seed(42)
idx <- createDataPartition(df$ChurnFlag, p = 0.75, list = FALSE)
train <- df[idx, ]; test <- df[-idx, ]

model <- glm(ChurnFlag ~ tenure + MonthlyCharges + Contract + PaymentMethod + InternetService + PaperlessBilling,
             data = train, family = binomial())
summary(model)
exp(coef(model)) # Odds ratios for executive interpretation

test$prob <- predict(model, newdata = test, type = "response")
roc_obj <- roc(test$ChurnFlag, test$prob, levels = c("No", "Yes"))
cat("Test ROC-AUC:", round(auc(roc_obj), 4), "\\n")
plot(roc_obj, main = "IBM Telco Churn — Logistic Regression ROC Curve", col = "#0E8A7D", lwd = 2.5)
"""),
        ("02_r_arima_ets_forecasting", "SARIMA & ETS Demand Forecasting in R", "forecast, ts(), ggplot2",
         """# R Project 02 — Retail Demand Forecasting (ETS vs. Auto-ARIMA)
library(tidyverse); library(forecast)

monthly <- read_csv("../../../mba-analytics-portfolio/02_retail_margin_inventory_optimization/data/processed/sql_07_monthly_category_demand.csv") %>%
  group_by(order_month) %>%
  summarise(units = sum(units_demanded), .groups = "drop") %>%
  arrange(order_month)

ts_units <- ts(monthly$units, start = c(2012, 1), frequency = 12)
train_ts <- window(ts_units, end = c(2014, 12))
test_ts  <- window(ts_units, start = c(2015, 1))

fit_ets   <- ets(train_ts)
fit_arima <- auto.arima(train_ts, seasonal = TRUE)
fc_ets    <- forecast(fit_ets, h = 12)
fc_arima  <- forecast(fit_arima, h = 12)

print(accuracy(fc_ets, test_ts))
print(accuracy(fc_arima, test_ts))
autoplot(fc_arima) + autolayer(test_ts, series = "Actual FY15") +
  ggtitle("FY2015 Monthly Unit Demand: Auto-ARIMA vs. Actual") + theme_minimal()
"""),
        ("03_r_kmeans_rfm_clustering", "RFM & K-Means Clustering in R", "dplyr, cluster, factoextra",
         """# R Project 03 — Customer RFM & K-Means Segmentation
library(tidyverse); library(cluster)

orders <- read_csv("../../../mba-analytics-portfolio/02_retail_margin_inventory_optimization/data/processed/tableau_retail_flat.csv") %>%
  mutate(`Order Date` = as.Date(`Order Date`))

ref_date <- max(orders$`Order Date`) + 1
rfm <- orders %>%
  group_by(`Customer ID`) %>%
  summarise(recency = as.numeric(ref_date - max(`Order Date`)),
            frequency = n_distinct(`Order ID`),
            monetary = sum(Sales), profit = sum(Profit), .groups = "drop")

rfm_scaled <- scale(log1p(rfm %>% select(recency, frequency, monetary)))
set.seed(42)
km <- kmeans(rfm_scaled, centers = 4, nstart = 25)
rfm$cluster <- factor(km$cluster)
print(rfm %>% group_by(cluster) %>% summarise(across(c(recency, frequency, monetary, profit), mean)))
ggplot(rfm, aes(recency, monetary, color = cluster)) + geom_point(alpha = 0.7) +
  theme_minimal() + ggtitle("Retail RFM Customer Segments (R K-Means, k=4)")
"""),
        ("04_r_survival_kaplan_meier", "Customer Survival & Hazard Analysis in R", "survival, survminer",
         """# R Project 04 — Subscription Survival Analysis (Kaplan-Meier by Contract)
library(tidyverse); library(survival); library(survminer)

df <- read_csv("../../../mba-analytics-portfolio/01_saas_retention_unit_economics/data/raw/Telco-Customer-Churn.csv") %>%
  mutate(event = ifelse(Churn == "Yes", 1, 0))

km_fit <- survfit(Surv(tenure, event) ~ Contract, data = df)
print(km_fit)
ggsurvplot(km_fit, data = df, pval = TRUE, risk.table = TRUE,
           palette = c("#D9534F", "#E59A24", "#0E8A7D"),
           title = "Retention Survival Curves by Contract Term (Kaplan-Meier)")
"""),
        ("05_r_anova_pricing_ab_test", "ANOVA & Two-Proportion Hypothesis Testing in R", "stats, prop.test, aov, TukeyHSD",
         """# R Project 05 — Regional Margin ANOVA & Credit Grade Hypothesis Test
library(tidyverse)

retail <- read_csv("../../../mba-analytics-portfolio/02_retail_margin_inventory_optimization/data/processed/tableau_retail_flat.csv") %>%
  mutate(margin_pct = ifelse(Sales > 0, Profit / Sales, NA_real_)) %>%
  filter(!is.na(margin_pct), margin_pct > -2, margin_pct < 1)

fit_aov <- aov(margin_pct ~ Region, data = retail)
print(summary(fit_aov))
print(TukeyHSD(fit_aov))

# Credit Grade default difference test (A vs D)
loans <- read_csv("../../../mba-analytics-portfolio/03_fintech_credit_risk_portfolio_sim/data/raw/credit_risk_dataset.csv")
gA <- filter(loans, loan_grade == "A"); gD <- filter(loans, loan_grade == "D")
print(prop.test(c(sum(gA$loan_status), sum(gD$loan_status)), c(nrow(gA), nrow(gD))))
"""),
    ]
    for folder, title, pkgs, code in projects:
        d = mk("02_r_rstudio_analytics", folder)
        (d / "analysis.R").write_text(code, encoding="utf-8")
        (d / "report_template.Rmd").write_text(f"---\ntitle: \"{title}\"\noutput: html_document\n---\n\n```{{r setup, include=FALSE}}\nknitr::opts_chunk$set(echo = TRUE, warning = FALSE, message = FALSE)\n```\n\n```{{r run}}\n{code}\n```\n", encoding="utf-8")
        (d / "README.md").write_text(f"# R / RStudio Project — {title}\n\n- **Packages:** `{pkgs}`\n- **Files:** `analysis.R` (standalone), `report_template.Rmd` (RMarkdown HTML report).\n- *Note: Rscript is not installed in this local environment; open directly in RStudio to execute and knit.*\n", encoding="utf-8")
    print("GAP TRACK 02 DONE: 5 R/RStudio analytics projects built!")


# -----------------------------------------------------------------------------
# TRACK 03: SNOWFLAKE DATA WAREHOUSING & QUERY OPTIMIZATION (5 .sql PROJECTS)
# -----------------------------------------------------------------------------
def build_track_03():
    scripts = [
        ("01_snowflake_medallion_dw_setup", "Snowflake Medallion Warehouse & RBAC Setup",
         """-- Snowflake Project 01: Enterprise Medallion Warehouse, Virtual Warehouses & RBAC
CREATE OR REPLACE DATABASE ANALYTICS_DW;
CREATE OR REPLACE SCHEMA ANALYTICS_DW.BRONZE_RAW;
CREATE OR REPLACE SCHEMA ANALYTICS_DW.SILVER_CLEAN;
CREATE OR REPLACE SCHEMA ANALYTICS_DW.GOLD_MARTS;

CREATE OR REPLACE WAREHOUSE WH_ETL_XS
  WAREHOUSE_SIZE = 'XSMALL' AUTO_SUSPEND = 60 AUTO_RESUME = TRUE INITIALLY_SUSPENDED = TRUE;
CREATE OR REPLACE WAREHOUSE WH_BI_S
  WAREHOUSE_SIZE = 'SMALL' AUTO_SUSPEND = 120 AUTO_RESUME = TRUE SCALING_POLICY = 'ECONOMY';

-- Least-privilege functional roles
CREATE ROLE IF NOT EXISTS ROLE_BI_ANALYST;
GRANT USAGE ON WAREHOUSE WH_BI_S TO ROLE ROLE_BI_ANALYST;
GRANT USAGE ON DATABASE ANALYTICS_DW TO ROLE ROLE_BI_ANALYST;
GRANT USAGE ON SCHEMA ANALYTICS_DW.GOLD_MARTS TO ROLE ROLE_BI_ANALYST;
GRANT SELECT ON ALL TABLES IN SCHEMA ANALYTICS_DW.GOLD_MARTS TO ROLE ROLE_BI_ANALYST;
"""),
        ("02_snowflake_clustering_query_tuning", "Clustering Keys & Partition Pruning Optimization",
         """-- Snowflake Project 02: Micro-Partition Pruning & Clustering Optimization
CREATE OR REPLACE TABLE ANALYTICS_DW.GOLD_MARTS.FACT_ORDERS (
    order_id STRING, order_date DATE, region STRING, product_id STRING,
    sales NUMBER(12,2), profit NUMBER(12,2), discount NUMBER(5,4), quantity INT
);

-- Cluster high-cardinality time-series fact table on common BI filter predicates
ALTER TABLE ANALYTICS_DW.GOLD_MARTS.FACT_ORDERS CLUSTER BY (order_date, region);

-- Monitor clustering depth & partition overlap before/after
SELECT SYSTEM$CLUSTERING_INFORMATION('ANALYTICS_DW.GOLD_MARTS.FACT_ORDERS', '(order_date, region)');

-- Compare execution time & bytes scanned via QUERY_HISTORY
SELECT query_id, execution_time/1000 AS sec, bytes_scanned/1e9 AS gb_scanned,
       partitions_scanned, partitions_total
FROM TABLE(INFORMATION_SCHEMA.QUERY_HISTORY())
WHERE execution_status = 'SUCCESS'
ORDER BY start_time DESC LIMIT 20;
"""),
        ("03_snowflake_streams_tasks_cdc", "Automated Incremental CDC with Streams & Tasks",
         """-- Snowflake Project 03: Event-Driven Incremental Pipeline (Streams + Tasks)
CREATE OR REPLACE STREAM ANALYTICS_DW.BRONZE_RAW.STRM_ORDERS_CDC
  ON TABLE ANALYTICS_DW.BRONZE_RAW.ORDERS_RAW APPEND_ONLY = FALSE;

CREATE OR REPLACE TASK ANALYTICS_DW.SILVER_CLEAN.TSK_MERGE_ORDERS
  WAREHOUSE = WH_ETL_XS
  SCHEDULE = 'USING CRON 0 * * * * UTC'
  WHEN SYSTEM$STREAM_HAS_DATA('ANALYTICS_DW.BRONZE_RAW.STRM_ORDERS_CDC')
AS
MERGE INTO ANALYTICS_DW.SILVER_CLEAN.ORDERS_CLEAN t
USING ANALYTICS_DW.BRONZE_RAW.STRM_ORDERS_CDC s
ON t.order_id = s.order_id
WHEN MATCHED AND s.METADATA$ACTION = 'DELETE' THEN DELETE
WHEN MATCHED AND s.METADATA$ACTION = 'INSERT' THEN UPDATE SET t.sales = s.sales, t.profit = s.profit
WHEN NOT MATCHED AND s.METADATA$ACTION = 'INSERT' THEN
  INSERT (order_id, order_date, sales, profit) VALUES (s.order_id, s.order_date, s.sales, s.profit);

ALTER TASK ANALYTICS_DW.SILVER_CLEAN.TSK_MERGE_ORDERS RESUME;
"""),
        ("04_snowflake_time_travel_zero_copy", "Zero-Copy Cloning & Time Travel Recovery Lab",
         """-- Snowflake Project 04: Zero-Copy Cloning (QA Staging) & Time Travel Recovery
-- Instant zero-storage-cost QA environment clone
CREATE OR REPLACE DATABASE ANALYTICS_DW_QA CLONE ANALYTICS_DW;

-- Recover accidentally deleted rows via Time Travel (up to 90 days Enterprise)
CREATE OR REPLACE TABLE ANALYTICS_DW.GOLD_MARTS.FACT_ORDERS_RECOVERED AS
SELECT * FROM ANALYTICS_DW.GOLD_MARTS.FACT_ORDERS BEFORE (OFFSET => -60*15); -- 15 min ago

-- Compare row diff against current table
SELECT COUNT(*) AS recovered_rows FROM ANALYTICS_DW.GOLD_MARTS.FACT_ORDERS_RECOVERED
UNION ALL
SELECT COUNT(*) FROM ANALYTICS_DW.GOLD_MARTS.FACT_ORDERS;
"""),
        ("05_snowflake_finops_credit_monitor", "Snowflake FinOps Credit Governance & Resource Monitor",
         """-- Snowflake Project 05: Warehouse Credit Cost Governance & Anomaly Watch
CREATE OR REPLACE RESOURCE MONITOR RM_ANALYTICS_MONTHLY
  WITH CREDIT_QUOTA = 250 FREQUENCY = MONTHLY START_TIMESTAMP = IMMEDIATELY
  TRIGGERS ON 75 PERCENT DO NOTIFY
           ON 95 PERCENT DO SUSPEND
           ON 105 PERCENT DO SUSPEND_IMMEDIATE;

ALTER WAREHOUSE WH_BI_S SET RESOURCE_MONITOR = RM_ANALYTICS_MONTHLY;

-- Credit burn attribution by warehouse & day (30-day lookback)
SELECT DATE_TRUNC('DAY', start_time) AS usage_day, warehouse_name,
       ROUND(SUM(credits_used), 2) AS total_credits,
       ROUND(SUM(credits_used) * 3.00, 2) AS est_cost_usd_at_3
FROM SNOWFLAKE.ACCOUNT_USAGE.WAREHOUSE_METERING_HISTORY
WHERE start_time >= DATEADD('DAY', -30, CURRENT_TIMESTAMP())
GROUP BY 1, 2 ORDER BY 1 DESC, 3 DESC;
"""),
    ]
    for folder, title, sql in scripts:
        d = mk("03_snowflake_data_warehousing", folder)
        (d / "snowflake_script.sql").write_text(sql, encoding="utf-8")
        (d / "README.md").write_text(f"# Snowflake Project — {title}\n\nProduction Snowflake SQL blueprint demonstrating enterprise warehousing, query tuning, CDC automation, zero-copy cloning, and FinOps credit control. File: `snowflake_script.sql`.\n", encoding="utf-8")
    print("GAP TRACK 03 DONE: 5 Snowflake Data Warehousing projects built!")


# -----------------------------------------------------------------------------
# TRACK 04: DBT (DATA BUILD TOOL) & DIMENSIONAL MODELING (5 MINI DBT PROJECTS)
# -----------------------------------------------------------------------------
def build_track_04():
    projects = [
        ("01_dbt_saas_mrr_waterfall", "saas_mrr_dbt", "stg_subscriptions", "mart_mrr_waterfall",
         "SELECT customer_id, month_date, mrr, LAG(mrr,1,0) OVER (PARTITION BY customer_id ORDER BY month_date) AS prev_mrr FROM {{ ref('stg_subscriptions') }}"),
        ("02_dbt_retail_star_schema", "retail_star_dbt", "stg_orders", "mart_retail_pvm",
         "SELECT category, sub_category, SUM(sales) AS sales, SUM(profit) AS profit, DIV0(SUM(profit), SUM(sales)) AS gm_pct FROM {{ ref('stg_orders') }} GROUP BY 1,2"),
        ("03_dbt_fintech_credit_marts", "credit_risk_dbt", "stg_loans", "mart_grade_spreads",
         "SELECT loan_grade, COUNT(*) AS loans, AVG(loan_status) AS pd_rate, AVG(loan_int_rate)/100 AS avg_apr FROM {{ ref('stg_loans') }} GROUP BY 1"),
        ("04_dbt_marketing_attribution", "marketing_dbt", "stg_ad_events", "mart_channel_roi",
         "SELECT channel, SUM(spend) AS total_spend, SUM(conversions) AS conv, DIV0(SUM(revenue), SUM(spend)) AS roas FROM {{ ref('stg_ad_events') }} GROUP BY 1"),
        ("05_dbt_hr_attrition_analytics", "hr_people_dbt", "stg_employees", "mart_dept_attrition",
         "SELECT department, COUNT(*) AS headcount, AVG(attrition_flag) AS attrition_pct, AVG(annual_salary) AS avg_sal FROM {{ ref('stg_employees') }} GROUP BY 1"),
    ]
    for folder, pname, stg, mart, mart_sql in projects:
        d = mk("04_dbt_dimensional_modeling", folder)
        (d / "models/staging").mkdir(parents=True, exist_ok=True)
        (d / "models/marts").mkdir(parents=True, exist_ok=True)
        (d / "dbt_project.yml").write_text(f"""name: '{pname}'
version: '1.0.0'
config-version: 2
profile: 'snowflake_prod'
model-paths: ["models"]
models:
  {pname}:
    staging:
      +materialized: view
    marts:
      +materialized: table
""", encoding="utf-8")
        (d / "models/staging" / f"{stg}.sql").write_text(f"SELECT * FROM {{{{ source('raw', '{stg.replace('stg_', '')}') }}}}\n", encoding="utf-8")
        (d / "models/marts" / f"{mart}.sql").write_text(f"{{{{ config(materialized='table', tags=['gold', 'exec_bi']) }}}}\n{mart_sql}\n", encoding="utf-8")
        (d / "models/marts/schema.yml").write_text(f"""version: 2
models:
  - name: {mart}
    description: "Gold business mart powering executive BI dashboards"
    columns:
      - name: "{mart_sql.split('SELECT ')[1].split(',')[0].strip()}"
        tests:
          - not_null
          - unique
""", encoding="utf-8")
        (d / "README.md").write_text(f"# dbt Project — `{pname}`\n\nIncludes `dbt_project.yml`, staging view (`{stg}.sql`), gold mart table (`{mart}.sql`), `schema.yml` data-quality tests (`unique`, `not_null`), and lineage:\n\n```mermaid\nflowchart LR\n  RAW[\"raw source\"] --> STG[\"{stg} (view)\"] --> MART[\"{mart} (table)\"]\n```\n", encoding="utf-8")
    print("GAP TRACK 04 DONE: 5 dbt Dimensional Modeling projects built!")


if __name__ == "__main__":
    build_track_01()
    build_track_02()
    build_track_03()
    build_track_04()
    print("ALL GAP TRACKS 01-04 (20 PROJECTS) COMPLETE!")
