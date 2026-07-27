# MyCareersFuture — Status

Standard interface adapter for MyCareersFuture job search and detail extraction.

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | verified | Keyword and filter search via live portal |
| Filters | verified | Location, salary, employment type, job function, and other filters supported |
| Search-result extraction | verified | Job cards with title, company, location, salary, employment type, skills |
| Job-detail extraction | verified | Full detail page with description, skills, salary, company info |
| Pagination / load-more | not_tested | |
| Headed execution | verified | |
| Headless execution | verified | |

## Notes

- Filter keys map to MyCareersFuture-specific fields (minimum_salary, employment_type, job_function, location, etc.)
- Browser setup is inline (uses own Playwright context, not shared `launch_browser`)
- Requires ChromeDebugProfile for authenticated access
