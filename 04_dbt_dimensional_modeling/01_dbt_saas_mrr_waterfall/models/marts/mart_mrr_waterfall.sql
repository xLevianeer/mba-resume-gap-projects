{{ config(materialized='table', tags=['gold', 'exec_bi']) }}
SELECT customer_id, month_date, mrr, LAG(mrr,1,0) OVER (PARTITION BY customer_id ORDER BY month_date) AS prev_mrr FROM {{ ref('stg_subscriptions') }}
