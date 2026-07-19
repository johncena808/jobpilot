# Careers@Gov Flow

**Last verified:** 2026-07-19 (fresh Playwright exploration)

## Observed human flow

1. **Entry point:** Open `https://jobs.careers.gov.sg/` — shows search page with 2000+ results.
2. **Search:** Use the search box (`input[type=text]` with placeholder "Search") to enter a keyword query. Press Enter to submit. URL updates to `?q=<query>`.
3. **Filters:** Click the "Filters" button to open a modal drawer with 4 accordion sections:
   - **Employment type** — tag-style selections (Permanent, Fixed Terms, etc.)
   - **Relevant experience required** — tag-style selections
   - **Organisations** — text search + checkbox list (type to find org)
   - **Job function** — text search + checkbox list
   - Click "Show results" to apply.
4. **Results:** 20 cards per page in `a.chakra-linkbox__overlay` elements. Each card shows:
   - Title (first line)
   - "New" badge (when applicable)
   - Agency | Category
   - Employment type (e.g., "Fixed Terms", "Permanent")
   - Closing date (e.g., "Closing on 30 Jul 2026")
5. **Navigation:** Click a card to open the detail page. URL pattern: `/jobs/hrp/<id>/<uuid>` or `/jobs/greenhouse/<id>`.
6. **Detail page:** Structured content with sections:
   - Organisation name (all-caps heading above title)
   - `h1` title
   - Employment type + Closing date
   - "What the role is" / "What you will be working on" — role description
   - "What we are looking for" — requirements
   - "About your application process" — closing info
   - "About <Organisation>" — company description
   - "Apply" button
7. **Organisation-specific portals:** Use `?a=<Agency Name>` URL parameter to filter by agency at the URL level (e.g., `?a=Government+Technology+Agency`). This is equivalent to selecting the org via the Filters UI.

## Fields reliably available
- Title, agency, employment type, closing date
- Full description with responsibilities, requirements
- Application URL

## Fields not available
- Salary, work arrangement, location (not in card), date posted (closing date instead)
