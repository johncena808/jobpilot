# Tech in Asia Jobs

This folder contains the live search and detail workflow for Tech in Asia Jobs.

Scripts:

- `search_jobs.py` — search by keyword and optional filters, then export JSON
- `job_details.py` — open one posting URL and export the structured detail page

Example usage:

```powershell
python .\tech-in-asia-jobs\search_jobs.py --keyword engineer --output .\tech-in-asia-jobs\output\search_engineer.json
python .\tech-in-asia-jobs\search_jobs.py --keyword engineer --filters-file .\tech-in-asia-jobs\sample_filters.json --headed
python .\tech-in-asia-jobs\job_details.py https://www.techinasia.com/jobs/03e5ace1-d904-40e2-bea6-cce539b92b63 --output .\tech-in-asia-jobs\output\job_details.json
```

Filter input fields use the site’s visible labels:

- `locations`
- `years_of_experience`
- `job_types`
- `job_functions`
- `minimum_salary`
- `has_equity`
- `skills`
- `industries`
- `company_sizes`
- `exclude_keywords`

