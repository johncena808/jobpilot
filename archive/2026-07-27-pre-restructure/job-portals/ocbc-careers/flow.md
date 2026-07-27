# OCBC Careers Flow

Last checked: 2026-07-18

1. Open the Workday search page at the OCBC entity URL.
2. Accept the cookie banner if it appears.
3. Search by keyword through the `q` query parameter.
4. Apply filters from the visible filter bar:
   - Country
   - Job Location
   - Entity
   - More
5. Inside `More`, expand and select from:
   - Organization
   - Job Function
   - Contract Type
   - Time Type
   - Remote Type
6. Read the result cards from `section[data-automation-id="jobResults"] li`.
7. Open a job detail via `a[data-automation-id="jobTitle"]`.
8. Extract title, remote type, locations, time type, posted date, requisition id, description, and apply URL.

Observed capability snapshot:
- Search roles: yes
- Filters: yes
- Job search results: yes
- Job details: yes

Status note:
- OCBC now has a stable Workday search and detail flow with filter support.
