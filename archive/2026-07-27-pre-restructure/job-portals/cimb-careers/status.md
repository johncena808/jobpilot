# CIMB Careers — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `verified` | Oracle Cloud recruitment portal; keyword via `?keyword=` parameter |
| Filters | `blocked` | Oracle Cloud portal does not expose simple filter URL params |
| Search-result extraction | `verified` | Results in `li.jobs-list-item` with title, location |
| Job-detail extraction | `verified` | Detail pages contain full description with sections |
| Pagination / load-more | `not_tested` | Only first page scanned |
| Headed execution | `verified` | Works with visible browser |
| Headless execution | `verified` | Works headless |

## Known limitations
- Company is always "CIMB" (not extracted per-job)
- Filters are applied via the Oracle Cloud UI, not via URL parameters
- Some detail pages may redirect to Oracle Cloud login if session expires

## Verification evidence
- Live Playwright check confirmed search results and detail page extraction
- `jobsearch.py --query "software engineer" --headless --max-pages 1` returns valid JSON
- `jobdetails.py --url <detail_url> --headless` returns valid JSON
