{{ config(materialized='table', tags=['gold', 'exec_bi']) }}
SELECT loan_grade, COUNT(*) AS loans, AVG(loan_status) AS pd_rate, AVG(loan_int_rate)/100 AS avg_apr FROM {{ ref('stg_loans') }} GROUP BY 1
