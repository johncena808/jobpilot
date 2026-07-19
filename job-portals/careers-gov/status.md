# Careers@Gov — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `verified` | Returns 20 results per query; supports keyword, agency, employment-type, experience, job-function filters |
| Filters | `verified` | Employment type, relevant experience, organisation, job function confirmed via UI and URL params |
| Search-result extraction | `verified` | Title, agency, category, employment type, closing date, URL extracted from `a.chakra-linkbox__overlay` cards |
| Job-detail extraction | `verified` | Full detail extraction: title, organisation, employment type, closing date, role summary, responsibilities, requirements, application process, about org, body text. HRP and Greenhouse formats both supported |
| Pagination / load-more | `partial` | Portal shows page count; full pagination not implemented (single page used by default) |
| Headed execution | `verified` | Works with Chrome profile in headed mode |
| Headless execution | `verified` | Works headless as tested |

## Verification evidence
- **Search:** `python jobsearch.py --query "software engineer" --headless` → 20 results
- **Filters:** `--filter employment_type=Full-Time` filters results correctly
- **Detail (HRP):** `python jobdetails.py --url <hrp_url> --headless` → 4609 chars, structured sections
- **Detail (Greenhouse):** `python jobdetails.py --url <greenhouse_url> --headless` → 5890 chars, both bracket formats handled
- **Role variations tested:** software engineer, cybersecurity engineer, manager, empty query
- **Unit tests:** 31/31 passing
- **Evidence:** `reports/targeted-reverification/careers-gov/`

## Example commands
```
python jobsearch.py --query "software engineer" --headless
python jobsearch.py --query "engineer" --filter employment_type="Fixed Terms" --headless
python jobsearch.py --query "manager" --filters filters.json --headless --max-pages 1
python jobdetails.py --url "https://jobs.careers.gov.sg/jobs/hrp/..." --headless
```

## Known limitations
- Location not exposed in individual result cards (only agency and category)
- Date posted not available; closing date extracted instead
- Pagination not fully implemented (portal's infinite scroll not wired)
- Requires Chrome profile for headed mode; headless works with standard browser launch
