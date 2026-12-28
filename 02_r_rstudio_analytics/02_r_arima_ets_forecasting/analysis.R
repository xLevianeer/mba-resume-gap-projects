# R Project 02 — Retail Demand Forecasting (ETS vs. Auto-ARIMA)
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
