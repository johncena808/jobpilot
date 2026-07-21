# Job Source API and Feed Review

Use this study to identify legitimate Singapore job-posting sources before implementation. The review must distinguish official APIs, partner APIs, public feeds, aggregator APIs, labour-market analytics APIs, and third-party scraper APIs.

The completed desk scan is [candidate-api-source-scan.md](./candidate-api-source-scan.md). Source-level verdicts are in [source viability cards](../source-viability-cards/README.md).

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

## Launch Classification

Use the governance classification values consistently: `approved_launch`, `research_only`, `partner_gated`, `market_analysis_only`, `scraper_prohibited`, `experimental`, `unavailable`, or `retired`.

Classification is use-specific. For example, Indeed Hiring Lab is `market_analysis_only`, while Indeed's public website is `scraper_prohibited` for automated listing ingestion.
