# A*STAR Careers Flow

**Last checked:** 2026-07-19

1. Open search URL: `https://careers.a-star.edu.sg/search/?searchResultView=LIST&q=<keyword>`
2. Result cards are rendered as `li[data-testid="jobCard"]` items with job title links (`a.jobCardTitle`), Requisition ID, and entity/division name
3. Click a job title link to navigate to the detail page at `https://careers.a-star.edu.sg/default/job/<title>/<reqId>-en_GB`
4. Detail page has:
   - h1 for job title
   - `.joblayouttoken-label` / `.rtltextaligneligible` pairs for meta fields (Requisition ID, Job Title, Posting Start Date, etc.)
   - Main content area for job description
5. A cookie banner appears on first load; the adapter accepts it automatically

## Fields reliably available
- Search: title, Requisition ID, company (A*STAR)
- Detail: title, requisition ID, posting date, job description
