{{ config(materialized='table', tags=['gold', 'exec_bi']) }}
SELECT category, sub_category, SUM(sales) AS sales, SUM(profit) AS profit, DIV0(SUM(profit), SUM(sales)) AS gm_pct FROM {{ ref('stg_orders') }} GROUP BY 1,2
