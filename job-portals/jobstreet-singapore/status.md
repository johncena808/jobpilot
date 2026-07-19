# JobStreet Singapore — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `verified` | 30 results extracted reliably via `a[data-automation='jobTitle']` selectors |
| Filters | `not_tested` | Filter support not verified |
| Search-result extraction | `verified` | Title, company, job URL from result cards. SEEK group portal with stable selectors |
| Job-detail extraction | `partial` | Works with Chrome profile in headed mode (6742 chars, full content). Headless blocked by Cloudflare |
| Pagination / load-more | `not_tested` | Not implemented |
| Headed execution | `verified` | Search works in any mode. Detail works with Chrome profile |
| Headless execution | `partial` | Search works headless (30 results). Detail pages blocked by Cloudflare in headless mode |

## Verification evidence
- **Search:** 30 results via `a[data-automation='jobTitle']` with company info
- **Detail (headed):** Full 6742 chars, Requirements, Salary, Company sections
- **Detail (headless):** Returns blocked by Cloudflare
- **Evidence:** `reports/detail-remediation/jobstreet-singapore/`

## Example commands
```
python jobsearch.py --query "software engineer" --headless
python jobdetails.py --url "https://sg.jobstreet.com/job/..." --headless
```

## Known limitations
- Detail pages blocked by Cloudflare in headless mode
- Detail extraction works in headed mode with Chrome profile
- Search directs to sg.jobstreet.com (automatic redirect from jobstreet.com.sg)
