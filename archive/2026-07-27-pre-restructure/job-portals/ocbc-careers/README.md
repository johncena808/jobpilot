# OCBC Careers Playwright scraper

This folder contains a small Playwright-based search and detail workflow for the OCBC Workday careers site.

## Search

```powershell
python .\ocbc-careers\search_jobs.py --keyword engineer --headed
python .\ocbc-careers\search_jobs.py --keyword engineer --filters-file .\ocbc-careers\sample_filters.json --headed
```

Results are written to `ocbc-careers/output/search_results.json` by default.
The default browser context is profile-free. Pass `--profile path\to\profile`
only when you explicitly want to reuse local cookies/session state.

## Job details

Pass a job URL from the search output:

```powershell
python .\ocbc-careers\job_details.py "https://ocbc.wd102.myworkdayjobs.com/en-US/External/job/OCBC-Singapore/AI-Platform-Engineer---AVP_JR00009566?q=engineer&Entity=6ab8fe885f6e100796eff37a95d20000" --headed
```

Details are written to `ocbc-careers/output/job_details.json` by default.

Supported filter groups:

- Country
- Job Location
- Entity
- Organization
- Job Function
- Contract Type
- Time Type
- Remote Type
