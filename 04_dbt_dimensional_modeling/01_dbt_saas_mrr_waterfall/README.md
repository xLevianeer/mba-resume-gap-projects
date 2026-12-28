# dbt Project — `saas_mrr_dbt`

Includes `dbt_project.yml`, staging view (`stg_subscriptions.sql`), gold mart table (`mart_mrr_waterfall.sql`), `schema.yml` data-quality tests (`unique`, `not_null`), and lineage:

```mermaid
flowchart LR
  RAW["raw source"] --> STG["stg_subscriptions (view)"] --> MART["mart_mrr_waterfall (table)"]
```
