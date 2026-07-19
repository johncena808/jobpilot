"""NodeFlair job search adapter — Cloudflare blocked.

Usage:
    python jobsearch.py --query "software engineer" [--headed|--headless]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from shared import SearchOutput, add_shared_args, emit_json, parse_filters, launch_browser, close_browser, clean_text

PORTAL = "NodeFlair"
BASE_URL = "https://nodeflair.com"


def search(page, query: str) -> list[dict]:
    try:
        page.goto(f"{BASE_URL}/jobs?q={query}", wait_until="domcontentloaded", timeout=30000)
    except Exception:
        return []
    page.wait_for_timeout(5000)

    # Detect Cloudflare
    title = page.title().lower()
    body = page.locator("body").inner_text()[:500].lower()
    if "cloudflare" in title or "just a moment" in body or "checking your browser" in body:
        return []

    # Try extracting job cards (React SPA — cards may not have direct links)
    cards = []
    links = page.locator("a[href]")
    for i in range(links.count()):
        try:
            href = links.nth(i).get_attribute("href") or ""
            if "/jobs/" in href and href.count("/") >= 3 and not href.endswith("/jobs"):
                text = clean_text(links.nth(i).inner_text())
                title = text if text else None
                job_url = href if href.startswith("http") else f"{BASE_URL}{href}"
                if title:
                    cards.append({
                        "title": title, "company": None, "location": "Singapore",
                        "employment_type": None, "date_posted": None, "summary": None,
                        "job_url": job_url, "source_id": None, "search_rank": i + 1,
                    })
        except Exception:
            continue
    return cards


def main() -> None:
    parser = argparse.ArgumentParser(description="Search NodeFlair jobs")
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
        warnings.append("No results extracted or site blocked by Cloudflare")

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
