# CIMB Careers Flow

**Last checked:** 2026-07-19

1. Open search URL: `https://ejox.fa.ap1.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_6/requisitions?keyword=<keyword>&mode=location`
2. Result cards are rendered as `li.jobs-list-item` with:
   - `h4.jobs-list-item__title` for job title
   - `a.jobs-list-item__link` for detail URL
   - `span.jobs-list-item__location` for location
3. Click a job title link to navigate to the detail page (Oracle Cloud candidate experience page)
4. Detail page has h1 for title and main content area for description
5. A cookie banner may appear; the adapter accepts it automatically

## Fields reliably available
- Search: title, location, company (set to "CIMB")
- Detail: title, description, location
