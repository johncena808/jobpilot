# Michael Page — Status

Standard interface adapter for Michael Page Singapore job search and detail extraction.

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | verified | Keyword-based search via jobs URL path |
| Filters | partial | Location filter supported via `--filter`; other filters unsupported |
| Search-result extraction | verified | Job tiles with title, location, contract type, salary |
| Job-detail extraction | verified | Full detail page with company, salary, sections |
| Pagination / load-more | not_tested | |
| Headed execution | verified | |
| Headless execution | verified | |

## Notes

- Search URL format: `https://www.michaelpage.com.sg/jobs/{query-slug}`
- Results use `.job-tile.search-job-tile` cards with links to `/job-detail/` pages
- Detail pages have sections: "About Our Client", "Job Description", "The Successful Applicant", "What's on Offer"
- Company name extracted from "About Our Client" section text
- Reference ID (JN-...) extracted from page title
- Cookie banner handled via OneTrust `#onetrust-accept-btn-handler`
- Browser setup uses inline Playwright context (not shared `launch_browser`)
