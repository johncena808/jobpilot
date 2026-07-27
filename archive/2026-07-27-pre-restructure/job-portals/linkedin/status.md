# LinkedIn — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `verified` | LinkedIn Jobs search via `?keywords=` parameter |
| Filters | `partial` | Location filter supported via `?location=`; other filters not via simple params |
| Search-result extraction | `verified` | Result cards with title, company, location, date posted |
| Job-detail extraction | `verified` | Detail pages at `/jobs/view/...` with description, criteria, company |
| Pagination / load-more | `not_tested` | Only first page scanned |
| Headed execution | `verified` | Works with visible browser |
| Headless execution | `verified` | Works headless |

## Known limitations
- LinkedIn may show a sign-in wall or rate-limit after many requests
- Location filter is supported; other filters (remote, date posted, salary) are applied via the UI
- Company names are extracted from result cards
- `--disable-blink-features=AutomationControlled` flag used to avoid detection

## Verification evidence
- Live Playwright check confirmed search results and detail page extraction
- `jobsearch.py --query "software engineer" --headless --max-pages 1` returns valid JSON
- `jobsearch.py --query "engineer" --filter location=Singapore --headless` returns filtered results
- `jobdetails.py --url <detail_url> --headless` returns valid JSON
