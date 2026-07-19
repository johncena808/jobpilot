# Tech in Asia Jobs Observations

Live browser pass on 2026-07-18.

What the site does:

- The landing/search page is `https://www.techinasia.com/jobs/search`.
- The search box accepts keywords through the `query=` URL parameter.
- The result list is real and stable for broad queries like `engineer`.
- Result cards are clickable and open stable posting URLs of the form `/jobs/<uuid>`.
- Exact queries can return zero results, so the search exporter should preserve the empty-result case.

Filter structure:

- Location is a separate dropdown with `On-site`, `Hybrid`, `Remote`, and country choices.
- The advanced filter modal contains:
  - Years of experience
  - Job type
  - Job Function
  - Salary
  - Skills
  - Industry
  - Company size
  - Exclude
- Salary exposes a minimum-salary input and a `Has equity` checkbox.
- Exclude exposes keyword entry plus an industry selector.

Detail page structure:

- Job detail pages expose:
  - title
  - company
  - location
  - date created
  - last updated
  - function
  - employment type
  - experience
  - vacancies
  - description section
  - required skills chips
  - apply URL
- The page also includes related jobs and company links, which can be useful but are not required for the main export.

