"""eFinancialCareers job search adapter.

Usage:
    python jobsearch.py --query "engineer" [--headed|--headless]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from shared import SearchOutput, add_shared_args, emit_json, parse_filters, launch_browser, close_browser, clean_text

PORTAL = "eFinancialCareers"
BASE_URL = "https://www.efinancialcareers.sg"


def search(page, query: str) -> list[dict]:
    url = f"{BASE_URL}/jobs/{query}?q={query}&countryCode=SG&radius=40&radiusUnit=km&pageSize=15"
    try:
        page.goto(url, wait_until="domcontentloaded", timeout=45000)
    except Exception:
        return []  # Timeout likely means blocked
    page.wait_for_timeout(5000)

    # Check for Cloudflare
    title = page.title().lower()
    body_start = page.locator("body").inner_text()[:300].lower()
    if "cloudflare" in title or "just a moment" in body_start or "checking your browser" in body_start:
        return []

    cards = []
    items = page.locator("div.component-card-job-search")
    count = items.count()
    for i in range(count):
        try:
            item = items.nth(i)
            title_el = item.locator("a.font-subtitle-3-medium.job-title")
            title = clean_text(title_el.inner_text())
            href = title_el.get_attribute("href")
            company = clean_text(item.locator("span.font-body-2.company-name").inner_text())
            location = clean_text(item.locator("li.icon-location span").inner_text())

            source_id = None
            if href and ".id" in href:
                m = re.search(r"\.id(\d+)", href)
                if m:
                    source_id = m.group(1)

            job_url = href if href and href.startswith("http") else f"{BASE_URL}{href}" if href else None
            employment_type = None
            # Try finding employment type
            item_text = item.inner_text()
            for et in ["Permanent", "Contract", "Temporary", "Full-Time"]:
                if et.lower() in item_text.lower():
                    employment_type = et
                    break

            if title:
                cards.append({
                    "title": title, "company": company, "location": location,
                    "employment_type": employment_type, "date_posted": None, "summary": None,
                    "job_url": job_url, "source_id": source_id, "search_rank": i + 1,
                })
        except Exception:
            continue
    return cards


def main() -> None:
    parser = argparse.ArgumentParser(description="Search eFinancialCareers jobs")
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

    filters_applied = {}
    filters_unsupported = {}
    if "location" in filters_req:
        filters_applied["location"] = filters_req["location"]
    for k in filters_req:
        if k not in filters_applied:
            filters_unsupported[k] = "Filter not supported on this portal"

    out = SearchOutput(
        portal=PORTAL, query=args.query,
        filters_requested=filters_req,
        filters_applied=filters_applied,
        filters_unsupported=filters_unsupported,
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
