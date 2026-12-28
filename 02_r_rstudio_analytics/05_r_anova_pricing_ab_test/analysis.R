# R Project 05 — Regional Margin ANOVA & Credit Grade Hypothesis Test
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
