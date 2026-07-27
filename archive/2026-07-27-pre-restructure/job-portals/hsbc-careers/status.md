# HSBC Careers — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `not_supported` | Overview page with location selector and "Find a role" workflow |
| Filters | `not_supported` | No search surface available |
| Search-result extraction | `not_supported` | No result cards present |
| Job-detail extraction | `not_supported` | No detail pages accessible |
| Pagination / load-more | `not_supported` | N/A |
| Headed execution | `not_supported` | N/A |
| Headless execution | `not_supported` | N/A |

## Known limitations
- Site is a global careers overview with country/location selector
- Job listings hand off to external application portals
- No direct vacancy list for extraction

## Verification evidence
- `blocked_portals_observation.json` confirms overview-only content
- `jobsearch.py` returns blocked response
- `jobdetails.py` returns blocked response
