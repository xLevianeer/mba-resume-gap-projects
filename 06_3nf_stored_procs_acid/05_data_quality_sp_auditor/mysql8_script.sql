-- MySQL 8.0: Automated DQ Audit Procedure Logging Pass/Fail Checks
CREATE TABLE dq_audit_log (
  run_id INT PRIMARY KEY AUTO_INCREMENT, check_name VARCHAR(80), failed_rows INT,
  status VARCHAR(10), checked_at DATETIME DEFAULT NOW()
);
DELIMITER $$
CREATE PROCEDURE sp_run_order_dq_checks()
BEGIN
  INSERT INTO dq_audit_log(check_name, failed_rows, status)
  SELECT 'negative_sales_check', COUNT(*), IF(COUNT(*)=0,'PASS','FAIL') FROM fact_orders WHERE sales < 0;
  INSERT INTO dq_audit_log(check_name, failed_rows, status)
  SELECT 'null_customer_id_check', COUNT(*), IF(COUNT(*)=0,'PASS','FAIL') FROM fact_orders WHERE customer_id IS NULL;
  INSERT INTO dq_audit_log(check_name, failed_rows, status)
  SELECT 'discount_over_cap_20pct', COUNT(*), IF(COUNT(*)=0,'PASS','WARN') FROM fact_orders WHERE discount > 0.20;
END$$
DELIMITER ;
