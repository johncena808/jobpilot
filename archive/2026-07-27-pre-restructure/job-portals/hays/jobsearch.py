"""Search Hays Singapore jobs and emit standardised JSON on stdout.

Usage:
    python jobsearch.py --query "software engineer" [--headed|--headless]
    python jobsearch.py --query "engineer" --headless --max-pages 1
"""

from __future__ import annotations

import argparse
import re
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

PORTAL = "Hays"
SITE = "https://www.hays.com.sg"


def main() -> None:
    parser = argparse.ArgumentParser(description="Search Hays Singapore jobs")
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

        # Hays uses /job-search/<slug>-jobs?q=<query> pattern
        query_slug = query.lower().replace(" ", "-")
        search_url = (
            f"{SITE}/job-search/{query_slug}-jobs"
            f"?q={query.replace(' ', '+')}"
        )

        info(f"Navigating to {search_url}")
        page.goto(search_url, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(3000)

        # Accept cookies if present
        cookie_btn = page.query_selector(
            "button:has-text('Accept All'), button:has-text('Accept Cookies'), "
            "button:has-text('Accept'), #onetrust-accept-btn-handler"
        )
        if cookie_btn:
            try:
                cookie_btn.click()
                page.wait_for_timeout(1000)
                info("Cookie banner accepted")
            except Exception as e:
                err(f"Cookie click failed: {e}")

        out = SearchOutput(
            portal=PORTAL,
            query=query,
            filters_requested=filters_req,
            filters_applied={},
            filters_unsupported={
                k: "Hays portal does not expose this filter parameter"
                for k in filters_req
            },
            pagination={"pages_scanned": 0, "has_more": False},
            warnings=[],
        )

        # Extract job card links
        job_links = page.query_selector_all("a[href*='/job-detail/']")
        info(f"Found {len(job_links)} job links")

        seen_urls = set()
        for idx, link in enumerate(job_links):
            if idx >= 20:
                break

            href = link.get_attribute("href")
            if not href:
                continue

            # Deduplicate by URL
            if href in seen_urls:
                continue
            seen_urls.add(href)

            title = link.inner_text().strip()

            # Navigate to the card's job-container to find location/salary
            container = link.evaluate_handle("el => el.closest('.job-container')")
            location = None
            salary = None
            if container:
                container_el = container.as_element()
                loc_el = container_el.query_selector("p.location span")
                if loc_el:
                    location = loc_el.inner_text().strip()
                sal_el = container_el.query_selector("p.salary span")
                if sal_el:
                    salary = sal_el.inner_text().strip()

            job_url = href if href.startswith("http") else normalize_url(href, SITE)

            out.add_result(
                JobResult(
                    title=title,
                    company="Hays (Recruitment Agency)",
                    location=location,
                    summary=salary,
                    job_url=job_url,
                    search_rank=idx + 1,
                )
            )

        # Check for pagination
        has_more = len(job_links) >= 20
        next_btn = page.query_selector(
            "a:has-text('Next'), button[aria-label='Next'], "
            "[rel='next'], a.pagination__next"
        )
        if next_btn and next_btn.is_visible() and next_btn.is_enabled():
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
