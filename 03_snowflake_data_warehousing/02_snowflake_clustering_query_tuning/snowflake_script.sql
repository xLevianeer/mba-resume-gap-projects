-- Snowflake Project 02: Micro-Partition Pruning & Clustering Optimization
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
