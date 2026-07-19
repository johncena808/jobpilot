# eFinancialCareers Flow

**Last verified:** 2026-07-19

## Observed human flow

1. **Entry point:** Open `https://www.efinancialcareers.sg/jobs/`.
2. **Search:** URL-based search with `q=<query>`, `countryCode=SG`, `pageSize=N` params.
3. **Results:** Cards in `div.component-card-job-search` with title in `a.font-subtitle-3-medium.job-title`, company in `span.font-body-2.company-name`, location in `li.icon-location span`.
4. **Detail:** Click job title link → navigates to `/jobs-<location>-<title>.id<job_id>`. Page loads job content with "Company Description", "Job Description", "Job ID" sections.
5. **Blockers:** Login wall (Google sign-in prompt) may appear but content is still visible below. Cloudflare occasionally blocks headless access.

## Capability snapshot
- Search: verified (15-20 results)
- Detail: verified (2000+ chars, accessible both headed and headless)
