# Wellfound — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `blocked` | Empty page rendered in both headed and headless modes |
| Filters | `blocked` | No visible controls or content |
| Search-result extraction | `blocked` | No result cards present |
| Job-detail extraction | `blocked` | No detail pages accessible |
| Pagination / load-more | `blocked` | Cannot verify |
| Headed execution | `blocked` | Renders empty page |
| Headless execution | `blocked` | Renders empty page |

## Known limitations
- Live URL rendered zero visible links, buttons, or search controls
- May require authentication or JavaScript rendering that fails in automation
- No stable public search or detail surface available

## Verification evidence
- Live Playwright check: no visible content in either mode
- `jobsearch.py` returns blocked response
- `jobdetails.py` returns blocked response
