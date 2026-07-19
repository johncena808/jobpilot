# Careers@Gov

This folder contains the live search and detail workflow for Careers@Gov.

Scripts:

- `search_jobs.py` — search by keyword and optional filters, then export JSON
- `job_details.py` — open one posting URL and export the structured detail page

Example usage:

```powershell
python .\careers-gov\search_jobs.py --keyword engineer --output .\careers-gov\output\search_engineer.json
python .\careers-gov\job_details.py https://jobs.careers.gov.sg/jobs/hrp/17846674/005056a3-d347-1fe1-a0c3-a22af2ac82ad --output .\careers-gov\output\job_details.json
```

Filter input fields use the site’s visible labels:

- `employment_types`
- `relevant_experience_required`
- `organisations`
- `job_functions`
- `sort_by`

