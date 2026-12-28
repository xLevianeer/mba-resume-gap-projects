# R Project 04 — Subscription Survival Analysis (Kaplan-Meier by Contract)
library(tidyverse); library(survival); library(survminer)

df <- read_csv("../../../mba-analytics-portfolio/01_saas_retention_unit_economics/data/raw/Telco-Customer-Churn.csv") %>%
  mutate(event = ifelse(Churn == "Yes", 1, 0))

km_fit <- survfit(Surv(tenure, event) ~ Contract, data = df)
print(km_fit)
ggsurvplot(km_fit, data = df, pval = TRUE, risk.table = TRUE,
           palette = c("#D9534F", "#E59A24", "#0E8A7D"),
           title = "Retention Survival Curves by Contract Term (Kaplan-Meier)")
