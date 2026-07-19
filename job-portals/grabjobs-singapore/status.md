# GrabJobs Singapore — Status

**Last verified:** 2026-07-19

| Capability | Status | Notes |
|---|---|---|
| Search | `blocked` | Cloudflare blocks all requests |
| Filters | `blocked` | Cannot access search surface |
| Search-result extraction | `blocked` | No results accessible |
| Job-detail extraction | `blocked` | Detail pages blocked by Cloudflare |
| Pagination / load-more | `blocked` | Cannot verify |
| Headed execution | `blocked` | Blocked by Cloudflare |
| Headless execution | `blocked` | Blocked by Cloudflare |

## Example commands
```
python jobsearch.py --query "engineer" --headless --max-pages 1
```

## Known limitations
- Cloudflare blocks all automated access
- No portal-specific workaround available
