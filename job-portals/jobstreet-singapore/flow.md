# JobStreet Singapore Flow

**Last verified:** 2026-07-19

## Observed human flow

1. **Entry point:** Open `https://sg.jobstreet.com/jobs?q=<query>` (redirects from jobstreet.com.sg).
2. **Search:** SEEK group portal with URL-based search. Results render server-side with stable `data-automation` attributes.
3. **Results:** 30 cards per page in `article[data-job-id]` elements. Title in `a[data-automation='jobTitle']`, company in `[data-automation='jobCompany']`.
4. **Detail:** Open job URL `https://sg.jobstreet.com/job/<id>`. Full content (6742 chars) with sections: Requirements, Salary, Company, About.
5. **Blockers:** Cloudflare blocks detail pages in headless mode. Works in headed mode with Chrome profile.

## Capability snapshot
- Search: verified (30 results, headless)
- Detail: partial (works headed with profile, blocked headless by Cloudflare)
