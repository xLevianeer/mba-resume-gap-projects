# dbt Project — `marketing_dbt`

Includes `dbt_project.yml`, staging view (`stg_ad_events.sql`), gold mart table (`mart_channel_roi.sql`), `schema.yml` data-quality tests (`unique`, `not_null`), and lineage:

```mermaid
flowchart LR
  RAW["raw source"] --> STG["stg_ad_events (view)"] --> MART["mart_channel_roi (table)"]
```
