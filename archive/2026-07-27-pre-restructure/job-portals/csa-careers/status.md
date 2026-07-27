# CSA Careers — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `verified` | Returns 20 results via `?a=Cyber+Security+Agency+of+Singapore` URL param |
| Filters | `verified` | Inherits Careers@Gov filter capabilities (employment type, experience, job function) |
| Search-result extraction | `verified` | Title, agency, category, employment type, closing date extracted |
| Job-detail extraction | `verified` | Full detail extraction with structured sections |
| Pagination / load-more | `partial` | Portal shows page count |
| Headed execution | `verified` | Works with Chrome profile in headed mode |
| Headless execution | `verified` | Works headless as tested |

## Verification evidence
- **Search:** `python jobsearch.py --query "cybersecurity" --headless` → 20 results, org=Cyber Security Agency of Singapore
- **Detail:** `python jobdetails.py --url <url> --headless` → 5976 chars, all sections extracted
- **Evidence:** `reports/targeted-reverification/csa-careers/`

## Example commands
```
python jobsearch.py --query "cybersecurity" --headless
python jobsearch.py --query "engineer" --filter employment_type="Full-Time" --headless
python jobdetails.py --url "https://jobs.careers.gov.sg/jobs/hrp/..." --headless
```

## Known limitations
- Same as Careers@Gov general (location not in cards, closing date instead of posted date)
- Organisation filter uses exact agency name via URL parameter `?a=...`
