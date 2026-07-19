# A*STAR Careers — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `verified` | SuccessFactors career portal; keyword via `?q=` parameter |
| Filters | `blocked` | Portal uses server-side faceted filters not exposed via simple URL params |
| Search-result extraction | `verified` | Results in `li[data-testid="jobCard"]` with title, Requisition ID, company (A*STAR) |
| Job-detail extraction | `verified` | Detail pages at `/default/job/...` contain full description and meta fields |
| Pagination / load-more | `not_tested` | Server-side pagination; only first page scanned |
| Headed execution | `verified` | Works with visible browser |
| Headless execution | `verified` | Works headless |

## Known limitations
- Filters (location, category, etc.) are applied server-side via the SuccessFactors UI, not via URL parameters
- Company is always "A*STAR" (not extracted per-job)
- Location defaults to "Singapore" since the portal lists Singapore-based roles

## Verification evidence
- Live Playwright check confirmed search results and detail page extraction
- `jobsearch.py --query "software engineer" --headless --max-pages 1` returns valid JSON
- `jobdetails.py --url <detail_url> --headless` returns valid JSON
