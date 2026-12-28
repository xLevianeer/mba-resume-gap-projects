# dbt Project — `credit_risk_dbt`

Includes `dbt_project.yml`, staging view (`stg_loans.sql`), gold mart table (`mart_grade_spreads.sql`), `schema.yml` data-quality tests (`unique`, `not_null`), and lineage:

```mermaid
flowchart LR
  RAW["raw source"] --> STG["stg_loans (view)"] --> MART["mart_grade_spreads (table)"]
```
