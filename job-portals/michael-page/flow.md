# Michael Page Flow

**Last verified:** 2026-07-19

1. Build search URL by converting the query to a slug: `https://www.michaelpage.com.sg/jobs/{query}`
2. Navigate to the URL and wait for job tiles to render (`.job-tile.search-job-tile`)
3. Accept cookie banner via OneTrust if present
4. Extract job tiles: each contains title, job URL, location, contract type, salary
5. Build job detail URL from the `/job-detail/` path in the tile link
6. Navigate to detail page, wait for content
7. Extract: title (`h1`), company name (from "About Our Client" section), salary, contract type
8. Parse page sections: "Job Description", "The Successful Applicant", "What's on Offer"
9. Extract reference ID (JN-...) from document title

Observed capability snapshot:
- Search roles: yes
- Filters: partial (location only)
- Job search results: yes
- Job details: yes
