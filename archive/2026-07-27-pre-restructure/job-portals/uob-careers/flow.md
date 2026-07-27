# UOB Careers Flow

**Last verified:** 2026-07-19

1. Navigate to UOB Workday portal at `https://uobgroup.wd3.myworkdayjobs.com/UOBExternal`
2. If query provided, append as `?q={query}` or interact with search input
3. Wait for page content to render (5s delay for Workday progressive rendering)
4. Extract job links from `a[href*="UOBExternal/job/"]` and `a[data-automation-id*="jobTitle"]`
5. Fallback: extract from all links and page text for job-like lines
6. Navigate to detail page URL
7. Wait for content (5s delay for Workday)
8. Extract: title (`h1` or data-automation-id), sections
9. Parse sections: Job Description, Qualifications, Requirements, Key Responsibilities, About the Role, Benefits
10. Search for labeled values using Workday-specific selectors

Observed capability snapshot:
- Search roles: yes
- Filters: partial (location only)
- Job search results: yes
- Job details: yes
