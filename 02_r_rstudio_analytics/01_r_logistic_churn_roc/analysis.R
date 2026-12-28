# R Project 01 — Subscription Churn Logistic Regression & ROC (RStudio Ready)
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
cat("Test ROC-AUC:", round(auc(roc_obj), 4), "\n")
plot(roc_obj, main = "IBM Telco Churn — Logistic Regression ROC Curve", col = "#0E8A7D", lwd = 2.5)
