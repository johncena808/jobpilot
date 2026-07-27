# DBS Careers — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `blocked` | Workday portal reported site-wide maintenance during check |
| Filters | `blocked` | Cannot access search surface |
| Search-result extraction | `blocked` | No results accessible |
| Job-detail extraction | `blocked` | No detail pages accessible |
| Pagination / load-more | `blocked` | Cannot verify |
| Headed execution | `blocked` | Blocked by Workday maintenance banner |
| Headless execution | `blocked` | Blocked by Workday maintenance banner |

## Known limitations
- Workday portal maintenance prevents any interaction
- No portal-specific fix can bypass site-wide outage
- Re-check when maintenance window ends

## Verification evidence
- Live Playwright check confirmed maintenance banner
- `jobsearch.py` returns blocked response
- `jobdetails.py` returns blocked response
