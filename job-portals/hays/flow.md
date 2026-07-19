# Hays Flow

**Last checked:** 2026-07-19

1. Open search URL: `https://www.hays.com.sg/jobs/?search=<keyword>`
2. Result cards are rendered as list items with:
   - `a#gtm_job_redirecttodetail` for job title and link
   - `.job-container p.location span` for location
   - `.job-container p.salary span` for salary
3. Click a job title to navigate to detail page at `https://www.hays.com.sg/job-detail/<slug>_<refId>`
4. Detail page has:
   - Job title in h1 or `.job-details h3`
   - `.job-summary dl` with key/value pairs (Pay, Job Type, Location, Industry, Ref, Closing date)
   - `.job-description` for the full job description
   - Section headers like "About Our Client", "Job Description", "The Successful Applicant", "What's on Offer"
5. A cookie consent banner appears; the adapter accepts it

## Fields reliably available
- Search: title, location, salary
- Detail: title, pay, job type, location, industry, reference number, description
