# YC Jobs (Work at a Startup) — Status

Standard interface adapter for YC Jobs job search and detail extraction.

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | verified | React-rendered search page with query parameter |
| Filters | partial | Location filter supported via `--filter`; other filters unsupported |
| Search-result extraction | verified | Company/job links extracted from React-rendered page |
| Job-detail extraction | verified | Rich detail extraction from visible page text (sections, salary, location, type) |
| Pagination / load-more | not_tested | |
| Headed execution | verified | |
| Headless execution | verified | |

## Notes

- YC Jobs is a React (Next.js) application at `https://www.workatastartup.com/jobs`
- Search URL format: `https://www.workatastartup.com/jobs?query=software+engineer`
- Search results are company cards linking to `/companies/{name}` pages (not individual job detail URLs)
- Detail pages at `/jobs/{id}` contain rich job information rendered client-side
- Extraction uses visible text section parsing (no server-side structured data)
- Page sections parsed: About The Team, What You'll Do, What You'll Bring, Qualities we look for
- Location, employment type, and work arrangement extracted from early meta lines
- Salary extracted from visible text when available
- Browser setup uses inline Playwright context (not shared `launch_browser`)
