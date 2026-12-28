# R Project 03 — Customer RFM & K-Means Segmentation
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
