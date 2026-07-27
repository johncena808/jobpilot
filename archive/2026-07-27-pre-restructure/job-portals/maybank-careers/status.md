# Maybank Careers — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `blocked` | Playwright navigation timed out |
| Filters | `blocked` | Cannot access search surface |
| Search-result extraction | `blocked` | No results accessible |
| Job-detail extraction | `blocked` | No detail pages accessible |
| Pagination / load-more | `blocked` | Cannot verify |
| Headed execution | `blocked` | Navigation timeout |
| Headless execution | `blocked` | Navigation timeout |

## Known limitations
- Portal URL repeatedly times out in Playwright
- May require different browser configuration or network conditions

## Verification evidence
- Live Playwright check: navigation consistently timed out
- `jobsearch.py` returns blocked response
- `jobdetails.py` returns blocked response
