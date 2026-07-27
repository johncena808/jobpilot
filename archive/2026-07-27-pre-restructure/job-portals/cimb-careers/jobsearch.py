"""Search CIMB Careers (Oracle Cloud) jobs and emit standardised JSON on stdout.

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

PORTAL = "CIMB-Careers"
CIMB_BASE = (
    "https://ejox.fa.ap1.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_6"
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Search CIMB Careers jobs")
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

        search_url = (
            f"{CIMB_BASE}/requisitions"
            f"?keyword={query.replace(' ', '+')}&mode=location"
        )
        info(f"Navigating to {search_url}")
        page.goto(search_url, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(5000)

        # Accept cookies if present
        cookie_btn = page.query_selector(
            "button:has-text('Accept All'), button:has-text('Accept Cookies'), "
            "button:has-text('Accept'), button:has-text('Allow All')"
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
                k: "CIMB Oracle Cloud portal does not expose this filter parameter"
                for k in filters_req
            },
            pagination={"pages_scanned": 0, "has_more": False},
            warnings=[],
        )

        # Extract job cards — Oracle Cloud uses div.job-tile.job-list-item
        job_cards = page.query_selector_all("div.job-tile.job-list-item")
        info(f"Found {len(job_cards)} job cards")

        for idx, card in enumerate(job_cards):
            if idx >= 20:
                break

            # Job title
            title_el = card.query_selector("span.job-tile__title")
            title = title_el.inner_text().strip() if title_el else None

            # Job detail link
            link_el = card.query_selector("a.job-list-item__link")
            href = link_el.get_attribute("href") if link_el else None

            # Location — inside posting-locations span
            loc_el = card.query_selector("posting-locations span")
            location = loc_el.inner_text().strip() if loc_el else None

            # Posting date
            date_el = card.query_selector(".job-list-item__job-info-value")
            date_posted = None
            if date_el:
                date_text = date_el.inner_text().strip()
                # Only use if it looks like a date
                if re.search(r"\d{2}/\d{2}/\d{4}", date_text):
                    date_posted = date_text

            job_url = href if (href and href.startswith("http")) else normalize_url(href, CIMB_BASE) if href else None

            out.add_result(
                JobResult(
                    title=title,
                    company="CIMB",
                    location=location,
                    date_posted=date_posted,
                    job_url=job_url,
                    source_id=None,
                    search_rank=idx + 1,
                )
            )

        # Check for pagination / more results
        has_more = len(job_cards) >= 20
        load_more = page.query_selector(
            "button:has-text('Load More'), button:has-text('Show More')"
        )
        if load_more and load_more.is_visible():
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
