# Indeed Singapore

## Scripts

- `search_jobs.py` searches Indeed Singapore and exports the visible results as JSON.
- `job_details.py` opens one job posting and exports the detail content as JSON.

## Examples

Headless search:

```powershell
python .\indeed-singapore\search_jobs.py "forward deployed engineer"
```

Headed search:

```powershell
python .\indeed-singapore\search_jobs.py "forward deployed engineer" --headed
```

Headless detail from the first search result:

```powershell
python .\indeed-singapore\job_details.py "forward deployed engineer"
```

Headed detail from a known job id:

```powershell
python .\indeed-singapore\job_details.py --job-id 830ad578736f99a7 --headed
```

## Notes

- The search page exposes filter chips such as Pay, Remote, Job type, Job Language, and Date posted.
- The first relevant result links through to a real `viewjob?jk=...` detail page.
- The scripts are designed to work in both headed and headless mode without needing a logged-in profile.
