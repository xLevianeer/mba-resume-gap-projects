{{ config(materialized='table', tags=['gold', 'exec_bi']) }}
SELECT department, COUNT(*) AS headcount, AVG(attrition_flag) AS attrition_pct, AVG(annual_salary) AS avg_sal FROM {{ ref('stg_employees') }} GROUP BY 1
