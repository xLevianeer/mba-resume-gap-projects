{{ config(materialized='table', tags=['gold', 'exec_bi']) }}
SELECT channel, SUM(spend) AS total_spend, SUM(conversions) AS conv, DIV0(SUM(revenue), SUM(spend)) AS roas FROM {{ ref('stg_ad_events') }} GROUP BY 1
