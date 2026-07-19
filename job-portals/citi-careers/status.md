# Citi Careers — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `verified` | Taleo/Oracle cloud recruitment portal; keyword via `?k=` parameter |
| Filters | `partial` | Location filter (`?l=`) supported via URL; other filters not exposed |
| Search-result extraction | `verified` | Results in `li.sr-job-item` with title, location, job type |
| Job-detail extraction | `verified` | Detail pages at `/job/...` contain title, description, meta, apply link |
| Pagination / load-more | `not_tested` | Only first page scanned |
| Headed execution | `verified` | Works with visible browser |
| Headless execution | `verified` | Works headless |

## Known limitations
- Location filter is supported; other filters (job category, job type) are applied via the UI and not via URL parameters
- Detail pages redirect to external Workday portal for applications
- Company is always "Citi"

## Verification evidence
- Live Playwright check confirmed search results and detail page extraction
- `jobsearch.py --query "software engineer" --headless --max-pages 1` returns valid JSON
- `jobsearch.py --query "engineer" --filter location=Singapore --headless` returns filtered results
- `jobdetails.py --url <detail_url> --headless` returns valid JSON
