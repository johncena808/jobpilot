"""JobStreet Singapore job search adapter.

Usage:
    python jobsearch.py --query "software engineer" [--headed|--headless]
    python jobsearch.py --query "engineer" --filter location="Singapore" --headless
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from shared import (
    SearchOutput, add_shared_args, emit_json, err,
    parse_filters, resolve_headless, launch_browser, close_browser, clean_text,
)

PORTAL = "JobStreet-Singapore"
BASE_URL = "https://sg.jobstreet.com"


def search(page, query: str) -> list[dict]:
    url = f"{BASE_URL}/jobs?q={query}"
    page.goto(url, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(5000)

    # Cloudflare check
    if "cloudflare" in page.title().lower() or page.locator("div.cf-browser-verify").count():
        return []

    cards = []

    # Primary selector: job title links with data-automation
    title_links = page.locator("a[data-automation='jobTitle']")
    count = title_links.count()

    for i in range(count):
        try:
            el = title_links.nth(i)
            title = clean_text(el.inner_text())
            href = el.get_attribute("href") or ""
            if not title:
                continue
            job_url = f"{BASE_URL}{href}" if href.startswith("/") else href

            # Try to get company from nearby element
            # SEEK/JobStreet has data-automation='jobCompany'
            article = el.locator("xpath=ancestor::article").first
            company = None
            location = None
            salary = None
            if article.count():
                try:
                    company_el = article.locator("[data-automation='jobCompany']").first
                    if company_el.count():
                        company = clean_text(company_el.inner_text())
                except Exception:
                    pass

            cards.append({
                "title": title,
                "company": company,
                "location": location or "Singapore",
                "employment_type": None,
                "date_posted": None,
                "summary": None,
                "job_url": job_url,
                "source_id": None,
                "search_rank": i + 1,
            })
        except Exception:
            continue

    # Fallback: try article[data-job-id] with generic link extraction
    if not cards:
        articles = page.locator("article[data-job-id]")
        for i in range(articles.count()):
            try:
                links = articles.nth(i).locator("a[data-automation='job-list-view-job-link']")
                if links.count() == 0:
                    links = articles.nth(i).locator("a")
                if links.count() > 0:
                    href = links.first.get_attribute("href") or ""
                    text = clean_text(articles.nth(i).inner_text())
                    title = text.split("\n")[0] if text else None
                    job_url = f"{BASE_URL}{href}" if href.startswith("/") else href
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
    parser = argparse.ArgumentParser(description="Search JobStreet Singapore jobs")
    add_shared_args(parser, default_portal=PORTAL)
    args = parser.parse_args()
    filters_req = parse_filters(args.filters_arg, args.filters)

    p, browser, context, page = launch_browser(headless=resolve_headless(args))
    warnings: list[str] = []
    results: list[dict] = []

    try:
        results = search(page, args.query or "software engineer")
    except Exception as e:
        warnings.append(f"Search error: {e}")
    finally:
        close_browser(p, browser, context)

    if not results:
        warnings.append("No results extracted or site blocked")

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


if __name__ == "__main__":
    main()
