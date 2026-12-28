# Git & Release Governance SOP (Analytics Teams)
- **Branch Model:** `main` (protected prod) ← `release/*` ← `feat/BI-<ticket>-*` / `fix/*`.
- **PR Gate:** 1 peer SQL/code review + green `analytics_ci.yml` DQ tests + updated data dictionary.
- **Tagging:** Semantic versions (`v1.2.0`) tied to quarterly KPI releases for audit rollback.
