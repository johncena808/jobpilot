# DSTA Careers Status

Standard interface adapter for DSTA Careers vacancies exposed through the public X0PA API.

Last checked: 2026-07-19

| Capability | Status |
|---|---|
| Search | verified |
| Filters | partial (API does not support filters) |
| Search-result extraction | verified |
| Job-detail extraction | verified |
| Pagination / load-more | not_supported |
| Headed execution | not_tested (API-based) |
| Headless execution | verified |

## Notes

- Uses `dsta_common.py` for API-based extraction — no Playwright.
- The search endpoint is `roboroy/api/v1/microsites/experienced-professionals/list`.
- Detail is fetched from `roboroy/api/v1/jobs/{id}`.
- The API returns all results in one page; `max-pages` is ignored.
- First verified detail: Principal Engineer/Senior Principal Engineer, Cloud and Platform Engineering.
- This file is the canonical per-portal status snapshot.
