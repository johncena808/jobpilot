# Indeed Singapore Observations

Last checked: 2026-07-18

What the live Playwright probe showed:

- The search endpoint works with the standard query string pattern: `https://sg.indeed.com/jobs?q=...&l=Singapore`.
- The search page is usable and shows visible filter chips for `Pay`, `Remote`, `Job type`, `Job Language`, and `Date posted`.
- Search results expose clickable job-title links with `data-jk` and `aria-label` metadata.
- Clicking the first relevant title link navigated to a real detail page at `viewjob?jk=...&from=serp&vjs=3`.
- The detail page showed a clear `Job details` section plus `Apply on company site` and `Report job`.

Short version:

- Search: yes
- Filters: yes
- Search results: yes
- Job details: yes

Code validation note:

- The local Playwright scripts now work in both headed and headless mode after matching the real Chrome user agent and using a normal browser context.
- Search returns a stable set of result links, and the first result opens a real `viewjob` detail page with `Apply on company site` and `Report job`.
