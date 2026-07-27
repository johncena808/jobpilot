"""Search Citi Careers (Taleo/Oracle) jobs and emit standardised JSON on stdout.

Usage:
    python jobsearch.py --query "software engineer" [--headed|--headless]
    python jobsearch.py --query "engineer" --filter location=Singapore --headless --max-pages 1
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))  # shared module

from playwright.sync_api import sync_playwright

from shared import (
    JobResult,
    SearchOutput,
    add_shared_args,
    emit_json,
    err,
    info,
    normalize_url,
    parse_filters,
    resolve_headless,
)

PORTAL = "Citi-Careers"
SITE = "https://jobs.citi.com"
SEARCH_URL = f"{SITE}/search-jobs"


def main() -> None:
    parser = argparse.ArgumentParser(description="Search Citi Careers jobs")
    add_shared_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    headless = resolve_headless(args)
    query = args.query or ""
    filters_req = parse_filters(args.filters_arg, args.filters)

    p, browser, context, page = None, None, None, None
    try:
        info(f"Launching browser (headless={headless})")
        p = sync_playwright().start()
        browser = p.chromium.launch(headless=headless)
        context = browser.new_context(
            viewport={"width": 1440, "height": 900},
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/126.0.0.0 Safari/537.36"
            ),
        )
        page = context.new_page()
        page.set_default_timeout(30000)

        # Build search URL with keyword and optional location
        search_url = f"{SEARCH_URL}?k={query.replace(' ', '+')}"
        location_filter = filters_req.get("location", "")
        if location_filter:
            search_url += f"&l={location_filter.replace(' ', '+')}"
        elif "location" in filters_req:
            search_url += f"&l={filters_req['location'].replace(' ', '+')}"

        info(f"Navigating to {search_url}")
        page.goto(search_url, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(2000)

        # Accept cookies if present
        cookie_btn = page.query_selector("#system-ialert-button, button:has-text('Accept'), button:has-text('Accept All')")
        if cookie_btn:
            try:
                cookie_btn.click()
                page.wait_for_timeout(1000)
                info("Cookie banner accepted")
            except Exception as e:
                err(f"Cookie click failed: {e}")

        # Extract result count
        result_count = 0
        count_el = page.query_selector("h2.sr-heading, span.sr-heading, .search-results-count")
        if count_el:
            count_text = count_el.inner_text().strip()
            import re
            count_match = re.search(r"(\d+)", count_text)
            if count_match:
                result_count = int(count_match.group(1))
        info(f"Found {result_count} results")

        # Extract job cards
        job_cards = page.query_selector_all("li.sr-job-item")
        info(f"Found {len(job_cards)} job cards on page")

        out = SearchOutput(
            portal=PORTAL,
            query=query,
            filters_requested=filters_req,
            filters_applied={},
            filters_unsupported={},
            pagination={"pages_scanned": 0, "has_more": False},
            warnings=[],
        )

        # Track which filters were applied
        applied = {}
        unsupported = {}

        for k, v in filters_req.items():
            if k == "location":
                applied[k] = v
            else:
                unsupported[k] = "Citi Taleo portal does not expose this filter via URL parameters"

        out.filters_applied = applied
        out.filters_unsupported = unsupported

        for idx, card in enumerate(job_cards):
            if idx >= 20:
                break

            # Job title and link
            link_el = card.query_selector("a.sr-job-item__link")
            title = link_el.inner_text().strip() if link_el else None
            href = link_el.get_attribute("href") if link_el else None

            job_id = link_el.get_attribute("data-job-id") if link_el else None

            # Facets — first is usually job type, second is location
            facets = card.query_selector_all(".sr-job-item__facet")
            job_type = None
            location = None
            for f in facets:
                text = f.inner_text().strip()
                if text and not job_type:
                    job_type = text
                elif text and not location:
                    location = text

            job_url = normalize_url(href, SITE) if href else None
            if not job_url and job_id:
                job_url = f"{SITE}/job/{job_id}"

            out.add_result(
                JobResult(
                    title=title,
                    company="Citi",
                    location=location,
                    employment_type=job_type,
                    job_url=job_url,
                    source_id=job_id,
                    search_rank=idx + 1,
                )
            )

        # Pagination
        has_more = result_count > len(out.results)
        next_btn = page.query_selector("a[aria-label='Next'], a:has-text('Next'), button:has-text('Next')")
        if next_btn and next_btn.is_visible():
            has_more = True

        out.pagination = {"pages_scanned": 1, "has_more": has_more}

        emit_json(out.to_dict())

    except Exception as exc:
        err(f"Search failed: {exc}")
        sys.exit(1)
    finally:
        if page:
            try:
                page.close()
            except Exception:
                pass
        if context:
            try:
                context.close()
            except Exception:
                pass
        if browser:
            try:
                browser.close()
            except Exception:
                pass
        if p:
            try:
                p.stop()
            except Exception:
                pass


if __name__ == "__main__":
    main()
