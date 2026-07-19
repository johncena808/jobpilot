# Tech Careers (Smart Nation) — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `blocked` | CloudFront 403 — site unreachable |
| Filters | `blocked` | Cannot access search surface |
| Search-result extraction | `blocked` | No results accessible |
| Job-detail extraction | `blocked` | No detail pages accessible |
| Pagination / load-more | `blocked` | Cannot verify |
| Headed execution | `blocked` | CloudFront 403 blocks all access |
| Headless execution | `blocked` | CloudFront 403 blocks all access |

## Known limitations
- CloudFront returns HTTP 403 for all requests
- Likely WAF/CloudFront blocking automated browsers
- No portal-specific workaround available

## Verification evidence
- Live Playwright check: CloudFront 403 on every attempt
- `jobsearch.py` returns blocked response
- `jobdetails.py` returns blocked response
