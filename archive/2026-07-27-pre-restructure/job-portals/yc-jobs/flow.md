# YC Jobs (Work at a Startup) Flow

**Last verified:** 2026-07-19

1. Navigate to `https://www.workatastartup.com/jobs` with optional `?query={query}`
2. Wait for React content to render using function-based detection
3. Extract links from `a[href*="/companies/"]` and `a[href*="/jobs/"]` anchors
4. Deduplicate by URL; collect title text and card context
5. Navigate to detail page URL (`/jobs/{id}`)
6. Wait for React content to render (no "Loading" text in body)
7. Extract: title (`h1`), headings, body text
8. Parse visible text for sections by scanning for keywords:
   - "About The Team", "What You'll Do", "What You'll Bring"
   - "Qualifications", "Qualities we look for", "We value"
   - "About the Company", "About Us"
9. Extract company name from first "About {CompanyName}" mention
10. Extract location, employment_type, work_arrangement from early meta lines
11. Extract salary from lines containing "$" and compensation keywords
12. Store all parsed sections in raw_sections for downstream use

Observed capability snapshot:
- Search roles: yes
- Filters: partial (location only)
- Job search results: yes (company card links)
- Job details: yes
