# dbt Project — `hr_people_dbt`

Includes `dbt_project.yml`, staging view (`stg_employees.sql`), gold mart table (`mart_dept_attrition.sql`), `schema.yml` data-quality tests (`unique`, `not_null`), and lineage:

```mermaid
flowchart LR
  RAW["raw source"] --> STG["stg_employees (view)"] --> MART["mart_dept_attrition (table)"]
```
