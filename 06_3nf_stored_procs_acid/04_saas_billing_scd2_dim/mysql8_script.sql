-- MySQL 8.0: SCD Type-2 Dimension Preserving Historical Pricing Tiers
CREATE TABLE dim_subscription_scd2 (
  surrogate_key BIGINT PRIMARY KEY AUTO_INCREMENT,
  customer_id VARCHAR(30) NOT NULL,
  plan_tier VARCHAR(30) NOT NULL,
  mrr DECIMAL(10,2) NOT NULL,
  valid_from DATE NOT NULL,
  valid_to DATE DEFAULT '9999-12-31',
  is_current TINYINT(1) DEFAULT 1,
  INDEX idx_cust_curr (customer_id, is_current)
);
