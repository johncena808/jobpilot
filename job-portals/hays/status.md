# Hays — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `verified` | Hays Singapore job search via `?search=` parameter |
| Filters | `blocked` | Hays portal does not expose simple filter URL params |
| Search-result extraction | `verified` | Result cards with title, location, salary |
| Job-detail extraction | `verified` | Detail pages at `/job-detail/...` with full description and meta |
| Pagination / load-more | `not_tested` | Only first page scanned |
| Headed execution | `verified` | Works with visible browser |
| Headless execution | `verified` | Works headless |

## Known limitations
- Company is set to "Hays (Recruitment Agency)" as Hays is a recruiter, not the hiring company
- Filters are applied via the UI, not via URL parameters
- Some detail pages may have variable structure

## Verification evidence
- Live Playwright check confirmed search results and detail page extraction
- `jobsearch.py --query "software engineer" --headless --max-pages 1` returns valid JSON
- `jobdetails.py --url <detail_url> --headless` returns valid JSON
