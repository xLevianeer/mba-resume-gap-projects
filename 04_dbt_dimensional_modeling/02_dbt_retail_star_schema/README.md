# dbt Project — `retail_star_dbt`

Includes `dbt_project.yml`, staging view (`stg_orders.sql`), gold mart table (`mart_retail_pvm.sql`), `schema.yml` data-quality tests (`unique`, `not_null`), and lineage:

```mermaid
flowchart LR
  RAW["raw source"] --> STG["stg_orders (view)"] --> MART["mart_retail_pvm (table)"]
```
