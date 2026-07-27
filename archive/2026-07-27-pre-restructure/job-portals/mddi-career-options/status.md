# MDDI Career Options — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `verified` | Returns ~18 results via `?a=Ministry+of+Digital+Development+and+Information` URL param |
| Filters | `verified` | Inherits Careers@Gov filter capabilities |
| Search-result extraction | `verified` | Title, agency, category, employment type, closing date extracted |
| Job-detail extraction | `verified` | Full detail extraction with structured sections |
| Pagination / load-more | `partial` | Portal shows page count |
| Headed execution | `verified` | Works with Chrome profile in headed mode |
| Headless execution | `verified` | Works headless as tested |

## Verification evidence
- **Search:** `python jobsearch.py --query "manager" --headless` → 18 results, org=Ministry of Digital Development and Information
- **Detail:** `python jobdetails.py --url <url> --headless` → 3512 chars, sections for "What you will be working on" and "What we are looking for"
- **Evidence:** `reports/targeted-reverification/mddi-career-options/`

## Example commands
```
python jobsearch.py --query "manager" --headless
python jobsearch.py --query "director" --filter employment_type="Permanent" --headless
python jobdetails.py --url "https://jobs.careers.gov.sg/jobs/hrp/..." --headless
```

## Known limitations
- Same as Careers@Gov general
- Organisation filter uses full ministry name via URL parameter `?a=Ministry+of+Digital+Development+and+Information`
