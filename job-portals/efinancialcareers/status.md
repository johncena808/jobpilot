# eFinancialCareers — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `verified` | 15-20 results extracted. Works reliably with Chrome profile in headed mode |
| Filters | `not_tested` | Filter support not verified |
| Search-result extraction | `verified` | Title, company, location, employment type, source ID from card components |
| Job-detail extraction | `verified` | Title, company, location, description (2000+ chars), source ID extracted. Accessible in both headed and headless modes |
| Pagination / load-more | `not_tested` | Page size parameter supported, pagination not tested |
| Headed execution | `verified` | Works with Chrome profile |
| Headless execution | `partial` | Detail extraction works headless. Search may require profile in headless due to Cloudflare |

## Verification evidence
- **Search:** 15-20 results from `div.component-card-job-search` cards
- **Detail:** Full extraction from live URL — title, company, description  
- **Detail URL tested:** `https://www.efinancialcareers.sg/jobs-Singapore-Singapore-...id24491009`
- **Evidence:** `reports/detail-remediation/efinancialcareers/`

## Example commands
```
python jobsearch.py --query "engineer" --headless
python jobdetails.py --url "https://www.efinancialcareers.sg/jobs/..." --headless
```

## Known limitations
- Search page may trigger Cloudflare in headless mode without Chrome profile
- Login wall on detail page may hide some content for certain job postings
- Salary extraction not implemented
