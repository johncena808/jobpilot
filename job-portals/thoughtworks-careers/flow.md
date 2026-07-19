# Thoughtworks Careers Flow

**Last verified:** 2026-07-19

1. Navigate to `https://www.thoughtworks.com/careers/jobs`
2. Wait for job listing page to render
3. Accept cookie banner via OneTrust if present
4. Extract all job links (`a[href*="/careers/jobs/"]`) with title text
5. Filter out non-job links (home page, etc.)
6. Build full detail URL from relative links
7. Navigate to detail page URL
8. Extract: title (`h1`), company from JSON-LD (hiringOrganization), location (jobLocation), datePosted
9. Parse page sections: Job Description, Qualifications, About the Role, What we offer, About Us
10. Store structured data from JSON-LD scripts

Observed capability snapshot:
- Search roles: yes
- Filters: partial (location only)
- Job search results: yes
- Job details: yes
