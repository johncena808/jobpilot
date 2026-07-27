# IMDA Careers — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `not_supported` | Careers overview with role/profile pathways and external application links |
| Filters | `not_supported` | No search surface available |
| Search-result extraction | `not_supported` | No result cards present |
| Job-detail extraction | `not_supported` | No detail pages accessible |
| Pagination / load-more | `not_supported` | N/A |
| Headed execution | `not_supported` | N/A |
| Headless execution | `not_supported` | N/A |

## Known limitations
- Site is a career pathway overview, not a job vacancy board
- Job applications handled through external portals

## Verification evidence
- `blocked_portals_observation.json` confirms overview content
- Live Playwright check found no search or listing surface
- `jobsearch.py` returns blocked response
- `jobdetails.py` returns blocked response
