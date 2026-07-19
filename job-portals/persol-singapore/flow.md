# PERSOL Singapore Flow

**Last verified:** 2026-07-19

1. Navigate to `https://jobs.persolsingapore.com/` with optional `?search={query}`
2. Wait for job cards to render
3. Extract job links from job-related anchors (`a[href*="/detail/"]`, `a[class*="job"]`)
4. Each result includes job ID (#706999), title, location, category, employment type, and salary
5. Navigate to detail page at `/detail/{id}` path
6. Wait for content
7. Parse page sections by scanning for keywords:
   - "Job Description", "Requirements", "Qualifications", "Responsibilities"
   - "Company Description", "About the Company"
   - "Benefits", "What we offer"
8. Extract: title (`h1`), company name, description, requirements, sections

Observed capability snapshot:
- Search roles: yes
- Filters: partial (location only)
- Job search results: yes
- Job details: yes
