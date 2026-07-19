# LinkedIn Flow

**Last checked:** 2026-07-19

1. Open search URL: `https://www.linkedin.com/jobs/search/?keywords=<keyword>&location=<location>`
2. Results are rendered in `.jobs-search__results-list` as list items with:
   - `.base-search-card__title` for job title
   - `.base-search-card__subtitle` for company name
   - `.job-search-card__location` for location
   - `time` element for date posted
   - `a.base-card__full-link` for job detail URL (contains `/jobs/view/<id>`)
3. Click a job title to open detail page at `https://www.linkedin.com/jobs/view/<id>/`
4. Detail page has:
   - `h1.top-card-layout__title` for job title
   - `.topcard__org-name-link` for company
   - `.topcard__flavor--bullet` for location
   - `.description__job-criteria-item` elements for seniority, employment type, job function, industries
   - `.description__text` or `.show-more-less-html__markup` for full description
5. A cookie banner may appear; the adapter accepts it
6. Sometimes a sign-in wall appears which limits visibility

## Fields reliably available
- Search: title, company, location, date posted, job ID
- Detail: title, company, location, employment type, seniority level, description, criteria
