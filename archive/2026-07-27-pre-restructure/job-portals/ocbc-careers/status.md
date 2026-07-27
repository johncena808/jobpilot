# OCBC Careers — Status

Standard interface adapter for OCBC vacancies exposed through Workday.

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | verified | Keyword search via `--query` parameter |
| Filters | verified | Country, location, organization, job function, contract type, time type, remote type via `--filter` |
| Search-result extraction | verified | Result card extraction with title, company, location, posted date, requisition ID, and job URL |
| Job-detail extraction | verified | Full description, structured sections, location, time type, remote type, and apply URL |
| Pagination / load-more | not_tested | |
| Headed execution | verified | |
| Headless execution | verified | |

## Notes

- Uses Workday portal at `ocbc.wd102.myworkdayjobs.com`
- Filter keys map to OCBC-specific fields (countries, locations, organizations, job_functions, contract_types, time_types, remote_types)
