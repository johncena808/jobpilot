# NodeFlair — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `blocked` | Cloudflare blocks all automated access. Search page shows "Just a moment..." challenge |
| Filters | `blocked` | Cannot access search surface |
| Search-result extraction | `blocked` | No results accessible |
| Job-detail extraction | `blocked` | Detail pages blocked by Cloudflare |
| Pagination / load-more | `blocked` | Cannot verify |
| Headed execution | `blocked` | Cloudflare blocks in both headed and headless modes |
| Headless execution | `blocked` | Cloudflare blocks all automated access |

## Verification evidence
- Search returns Cloudflare "Just a moment..." page
- Detail page returns Cloudflare challenge
- Both headed and headless modes produce the same result
- **Evidence:** `reports/detail-remediation/nodeflair/`

## Example commands
```
python jobsearch.py --query "software engineer" --headless
python jobdetails.py --url "https://nodeflair.com/jobs/..." --headless
```

## Known limitations
- Cloudflare blocks all automated access
- No portal-specific workaround available
- Site uses React SPA rendering with aggressive bot protection
