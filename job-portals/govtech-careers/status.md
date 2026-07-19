# GovTech Careers — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `verified` | Returns 20 results via `?a=Government+Technology+Agency` URL param |
| Filters | `verified` | Inherits Careers@Gov filter capabilities |
| Search-result extraction | `verified` | Title, agency, category, employment type, closing date extracted |
| Job-detail extraction | `verified` | Full detail extraction. Greenhouse job format handled (bracketed `[What you will be working on]` headings) |
| Pagination / load-more | `partial` | Portal shows page count |
| Headed execution | `verified` | Works with Chrome profile in headed mode |
| Headless execution | `verified` | Works headless as tested |

## Verification evidence
- **Search:** `python jobsearch.py --query "engineer" --headless` → 20 results, org=Government Technology Agency
- **Detail (Greenhouse):** `python jobdetails.py --url <greenhouse_url> --headless` → 5890 chars, responsibilities+requirements extracted
- **Evidence:** `reports/targeted-reverification/govtech-careers/`

## Example commands
```
python jobsearch.py --query "engineer" --headless
python jobsearch.py --query "developer" --filter employment_type="Full-Time" --headless
python jobdetails.py --url "https://jobs.careers.gov.sg/jobs/greenhouse/..." --headless
```

## Known limitations
- Same as Careers@Gov general
- Greenhouse job pages use `[bracketed headings]` format — handled by heading normalization
