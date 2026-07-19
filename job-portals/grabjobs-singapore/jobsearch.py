"""GrabJobs Singapore job search adapter — Cloudflare blocked."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from shared import SearchOutput, add_shared_args, emit_json, parse_filters, launch_browser, close_browser

PORTAL = "GrabJobs-Singapore"
BASE_URL = "https://www.grabjobs.co"


def search(page, query: str) -> list[dict]:
    url = f"{BASE_URL}/search?q={query}&location=Singapore"
    page.goto(url, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(5000)

    if "cloudflare" in page.title().lower() or page.locator("div.cf-browser-verify").count():
        return []

    cards = []
    items = page.locator("a[href*='/job/'], div.job-card, div[class*='job']")
    count = items.count()
    for i in range(count):
        try:
            text = items.nth(i).inner_text()
            href = items.nth(i).get_attribute("href") or ""
            if text.strip():
                cards.append({
                    "title": text.split("\n")[0] if text else None,
                    "company": None, "location": "Singapore",
                    "employment_type": None, "date_posted": None, "summary": None,
                    "job_url": href if href.startswith("http") else f"{BASE_URL}{href}",
                    "source_id": None, "search_rank": i + 1,
                })
        except Exception:
            continue
    return cards


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    add_shared_args(parser, default_portal=PORTAL)
    args = parser.parse_args()
    filters_req = parse_filters(args.filters_arg, args.filters)

    p, browser, context, page = launch_browser(resolve_headless(args))
    warnings: list[str] = []
    results: list[dict] = []

    try:
        results = search(page, args.query or "software engineer")
    except Exception as e:
        warnings.append(f"Search error: {e}")
    finally:
        close_browser(p, browser, context)

    if not results:
        warnings.append("Site blocked by Cloudflare — no results extracted")

    out = SearchOutput(
        portal=PORTAL, query=args.query,
        filters_requested=filters_req, filters_applied={},
        filters_unsupported={k: "Portal blocked by Cloudflare" for k in filters_req},
        results=results,
        pagination={"pages_scanned": 1, "has_more": False},
        warnings=warnings,
    )
    emit_json(out.to_dict())


def resolve_headless(args):
    if args.headed:
        return False
    return True


if __name__ == "__main__":
    main()
