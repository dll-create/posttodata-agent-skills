---
name: ad-library-research
description: Inspect public Meta Ad Library creatives (by brand name) and Google Ads Transparency creatives (by company domain) via PostToData with strict non-fabrication guardrails.
---

# Meta & Google Ad Library Research

## Procedure

1. Use the correct input format per library:
   - **Meta Ad Library (`meta_ads`)**: supply a brand or company name (e.g. `Nike`).
   - **Google Ads Transparency (`google_ads`)**: supply a company domain (e.g. `nike.com`), never a product keyword or full URL.
2. Run one bounded search (`max_price_usd="0.006"`, `limit=5`) and inspect creative copy, formats, first/last shown dates, and source links.
3. **Never fabricate private metrics**: Do not infer ad spend, conversions, ROAS, targeting, or ROI from public creatives. Treat empty results as no public match on the first page, not proof of zero ad activity.
