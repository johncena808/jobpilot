# Job Source API and Feed Review

Use this study to identify legitimate Singapore job-posting sources before implementation. The review must distinguish official APIs, partner APIs, public feeds, aggregator APIs, labour-market analytics APIs, and third-party scraper APIs.

Start with [candidate-api-source-scan.md](./candidate-api-source-scan.md), then create one `SRC-` source viability card for any source that might move beyond research.

## Required Checks

| Check | Why it matters |
|---|---|
| Singapore posting coverage | A general jobs API may not cover Singapore well. |
| Live job-search support | Some APIs are posting-only, apply-only, or analytics-only. |
| Legitimacy and permission | Technical access does not mean launch permission. |
| Free tier or cost | A source may be free for testing, paid for production, or partner-only. |
| Terms and attribution | JobPilot must respect source-owner conditions and visible attribution. |
| Freshness and availability | Stale jobs create user harm and bad recommendations. |
| Provenance and identifiers | Users need source URL, retrieval time, posting ID, and availability state. |
| Rate limits and degradation | The app needs safe failure behaviour when the source is unavailable. |

## Fit Classification

Use these classifications:

- `best_candidate` - legitimate, Singapore-relevant, job-search capable, attributable, and feasible for first scope.
- `research_only` - useful for market context or hypotheses, not live job discovery.
- `partner_path` - legitimate but requires partnership, approval, or business onboarding.
- `experimental` - technically testable but not yet policy-approved.
- `unavailable` - not usable under current terms, access, cost, or technical constraints.
