---
name: pain-point-scanner
description: Run a bounded $0.007 three-platform scan across Reddit ($0.003), X ($0.003), and Hacker News ($0.001) to extract customer pain points, competitor complaints, and high-intent leads with direct source URLs.
---

# Cross-Platform Customer Pain-Point Scanner ($0.007/scan)

## Procedure

1. Choose one focused query (e.g. `"twitter api" alternative` or `"gummysearch" alternative`). Avoid bloated boolean `OR` strings when sorting by `latest`.
2. Execute three bounded calls via PostToData MCP (`search_posts`) or REST (`GET https://posttodata.com/v1/{platform}/search`):
   - `platform="reddit"`, `limit=10`, `max_price_usd="0.003"`
   - `platform="x"`, `limit=10`, `max_price_usd="0.003"`
   - `platform="hackernews"`, `limit=10`, `max_price_usd="0.001"`
3. Cluster returned threads into:
   - **Recurring Pain Points** (frequency + direct quotes + source URLs)
   - **Competitor Complaints** (pricing, reliability, missing features + source URLs)
   - **High-Intent Buying Leads** (users explicitly asking for alternatives or tools)
4. Report exact sample size, total billed USD from `meta.billing`, and never fabricate quotes or metrics.
