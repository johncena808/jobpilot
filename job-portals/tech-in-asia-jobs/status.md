# Tech in Asia Jobs — Status

Standard interface adapter for Tech in Asia job search and detail extraction.

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | verified | Keyword and filter search via live portal |
| Filters | verified | Location, salary range, employment type, function, seniority filters supported |
| Search-result extraction | verified | Job cards with title, company, location, salary, employment type |
| Job-detail extraction | verified | Full detail page with description, skills, company info, apply URL |
| Pagination / load-more | not_tested | |
| Headed execution | verified | |
| Headless execution | verified | |

## Notes

- Filter keys map to Tech in Asia-specific fields (locations, salary_min, salary_max, employment_types, functions, seniorities, exclude_keywords)
- Uses inline browser setup with shared `launch_browser` from `tech_in_asia_common`
