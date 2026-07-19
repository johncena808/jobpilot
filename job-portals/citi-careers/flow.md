# Citi Careers Flow

**Last checked:** 2026-07-19

1. Open search URL: `https://jobs.citi.com/search-jobs?k=<keyword>&l=<location>`
2. Cookie banner appears (#system-ialert-button); the adapter accepts it
3. Results are rendered as `li.sr-job-item` with:
   - `a.sr-job-item__link` for job title and link (has `data-job-id` attribute)
   - `.sr-job-item__facet` elements for location and job type
4. Click a job title link to open the detail page at `https://jobs.citi.com/job/<city>/<title>/287/<jobId>`
5. Detail page has:
   - `h1.job-title-heading` for job title
   - `.job-description` for description
   - `a.job-apply.top` for external apply link (redirects to Workday)
   - Meta fields: location, job req ID, posted date, job type
6. A cookie consent banner appears on detail pages too with "Accept All Cookies" option

## Fields reliably available
- Search: title, location, job type, job ID
- Detail: title, description, location, job type, apply URL
