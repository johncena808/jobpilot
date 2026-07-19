# JPMorganChase Careers — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `verified` | Oracle cloud HCM search surface works with keyword and location filters |
| Filters | `partial` | Location filter supported; all other filters unsupported |
| Search-result extraction | `verified` | Job grid item extraction works including relative URL normalization |
| Job-detail extraction | `verified` | Detail page title, location, description, about\_us extracted |
| Pagination / load-more | `not_supported` | Portal returns all results on single page; no load-more mechanism implemented |
| Headed execution | `verified` | Works in headed mode |
| Headless execution | `verified` | Works in headless mode |

## Known limitations
- Only `location` filter is supported; other filter keys are reported as unsupported.
- No pagination implementation — portal surfaces results on one page.

## Verification evidence
- `jobsearch.py`: keyword and location parameters produce filtered results; output emitted as standard schema JSON on stdout.
- `jobdetails.py`: detail pages render title, location, job description, about us, and apply button state.
