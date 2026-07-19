# Thoughtworks Careers — Status

Standard interface adapter for Thoughtworks Careers job search and detail extraction.

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | verified | Job listing page at thoughtworks.com/careers/jobs |
| Filters | partial | Location filter supported via `--filter`; other filters unsupported |
| Search-result extraction | verified | Job links with titles from careers listing page |
| Job-detail extraction | verified | Detail page with JSON-LD metadata, sections, company info |
| Pagination / load-more | not_tested | |
| Headed execution | verified | |
| Headless execution | verified | |

## Notes

- Search navigates to the main jobs listing page and extracts job links to `/careers/jobs/{id}`
- Job links are extracted from `a[href*="/careers/jobs/"]` anchors
- Detail pages contain JSON-LD structured data (hiringOrganization, jobLocation, datePosted)
- Page sections parsed by scanning for keywords: Job Description, Qualifications, About the Role, etc.
- Company defaults to "Thoughtworks" when not explicitly found
- Browser setup uses inline Playwright context (not shared `launch_browser`)
