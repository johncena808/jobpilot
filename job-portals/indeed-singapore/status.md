# Indeed Singapore Status

Last checked: 2026-07-19

| Capability | Status |
|---|---|
| Search | verified |
| Filters | verified |
| Search-result extraction | verified |
| Job-detail extraction | verified |
| Pagination / load-more | not_tested |
| Headed execution | verified |
| Headless execution | verified |

Notes

- Location is extracted from the `--filter location=<value>` argument; all other filter keys are marked unsupported.
- The live search page exposes filter chips for Pay, Remote, Job type, Job Language, and Date posted, but these are applied client-side and not accessible via the automated interface.
- Job titles link to `viewjob?jk=...` detail pages.
- Detail pages contain `Job details`, `Apply on company site`, and `Report job` sections.
- Pagination / load-more beyond the initial page has not been tested.
