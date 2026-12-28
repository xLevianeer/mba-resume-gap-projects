-- Snowflake Project 04: Zero-Copy Cloning (QA Staging) & Time Travel Recovery
-- Instant zero-storage-cost QA environment clone
CREATE OR REPLACE DATABASE ANALYTICS_DW_QA CLONE ANALYTICS_DW;

-- Recover accidentally deleted rows via Time Travel (up to 90 days Enterprise)
CREATE OR REPLACE TABLE ANALYTICS_DW.GOLD_MARTS.FACT_ORDERS_RECOVERED AS
SELECT * FROM ANALYTICS_DW.GOLD_MARTS.FACT_ORDERS BEFORE (OFFSET => -60*15); -- 15 min ago

-- Compare row diff against current table
SELECT COUNT(*) AS recovered_rows FROM ANALYTICS_DW.GOLD_MARTS.FACT_ORDERS_RECOVERED
UNION ALL
SELECT COUNT(*) FROM ANALYTICS_DW.GOLD_MARTS.FACT_ORDERS;
