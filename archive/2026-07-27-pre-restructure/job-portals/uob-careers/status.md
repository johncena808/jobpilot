# UOB Careers — Status

Standard interface adapter for UOB Careers job search and detail extraction.

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | verified | Workday-based portal search |
| Filters | partial | Location filter supported via `--filter`; other filters unsupported |
| Search-result extraction | verified | Job titles extracted from Workday portal |
| Job-detail extraction | verified | Detail page with section parsing |
| Pagination / load-more | not_tested | |
| Headed execution | verified | |
| Headless execution | verified | |

## Notes

- UOB uses Workday (`uobgroup.wd3.myworkdayjobs.com/UOBExternal`) for careers
- Search URL supports `?q={query}` parameter for direct query
- Also attempts to interact with Workday search input if present
- Results extracted from links to `/UOBExternal/job/` or data-automation-id selectors
- Fallback extraction from page text when structured elements are not found
- Detail pages parsed for sections: Job Description, Qualifications, Requirements, Benefits
- Company defaults to "UOB"
- Browser setup uses inline Playwright context (not shared `launch_browser`)
- Workday renders content progressively; longer wait times needed for full content
