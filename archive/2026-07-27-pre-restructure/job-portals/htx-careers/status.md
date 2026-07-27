# HTX Careers — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `not_supported` | Static careers overview; hands off to Careers@Gov or LinkedIn |
| Filters | `not_supported` | No search surface available |
| Search-result extraction | `not_supported` | No result cards present |
| Job-detail extraction | `not_supported` | No detail pages accessible |
| Pagination / load-more | `not_supported` | N/A |
| Headed execution | `not_supported` | N/A |
| Headless execution | `not_supported` | N/A |

## Known limitations
- Site describes career paths and teams at HTX
- Actual job vacancy search happens on Careers@Gov or LinkedIn
- No direct job listing or search on htx.gov.sg

## Verification evidence
- `blocked_portals_observation.json` confirms overview with external links to Careers@Gov/LinkedIn
- Live Playwright check: CTA "Search" button navigates to Careers@Gov
- `jobsearch.py` returns blocked response
- `jobdetails.py` returns blocked response
