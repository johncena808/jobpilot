# PERSOL Singapore — Status

Standard interface adapter for PERSOL Singapore job search and detail extraction.

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | verified | Job portal search at jobs.persolsingapore.com |
| Filters | partial | Location filter supported via `--filter`; other filters unsupported |
| Search-result extraction | verified | Job cards with title, location, salary, employment type |
| Job-detail extraction | verified | Detail page with title, company, sections |
| Pagination / load-more | not_tested | |
| Headed execution | verified | |
| Headless execution | verified | |

## Notes

- Correct portal URL: `https://jobs.persolsingapore.com/` (not `persol.com.sg/job-seekers/jobs/`)
- Search URL format: `https://jobs.persolsingapore.com/?search={query}`
- Results include job ID, title, location, category, employment type, and salary range
- Detail pages at `/detail/{id}` paths
- Browser setup uses inline Playwright context (not shared `launch_browser`)
