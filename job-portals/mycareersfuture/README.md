# MyCareersFuture Playwright scraper

The scripts use the public MyCareersFuture search and job-detail pages. They
do not log in, bookmark jobs, click Apply, or submit applications.

## Search

```powershell
python .\mycareersfuture\search_jobs.py --keyword "software engineer" --headed
python .\mycareersfuture\search_jobs.py --keyword "software engineer" --filters-file .\mycareersfuture\sample_filters.json --headed
```

Omit `--headed` for headless mode. The default browser context is profile-free.
Pass `--profile path\to\profile` only when you explicitly want to reuse local
cookies/session state. Results are written to
`mycareersfuture/output/search_results.json` by default.

## Job details

Pass a job URL from the search JSON:

```powershell
python .\mycareersfuture\job_details.py "https://www.mycareersfuture.gov.sg/job/..." --headed
```

Details are written to `mycareersfuture/output/job_details.json`.

Supported filter groups mirror the live search page:

- Minimum salary
- Employment type: Permanent, Full Time, Part Time, Contract, Temporary, Freelance, Internship/Attachment
- Job function
- Responsive companies
- Government support: all available, fresh graduates, mid-career attachments, mid-career switchers
- Flexible work arrangements: Flexi-Hours, Telecommuting, Employees Choice of Days Off, Staggered Time, Compressed Work Schedule, Creative Scheduling
- Job level: Senior Management, Middle Management, Manager, Professional, Senior Executive, Executive, Junior Executive, Non-executive, Fresh/entry level
- Location: Central, East, North, North-East, West, Islandwide
- Posted by: Direct Employers, Recruiters
- Sort order
