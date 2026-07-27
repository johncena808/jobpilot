"""Search A*STAR Careers (SuccessFactors) jobs and emit standardised JSON on stdout.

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

PORTAL = "A*STAR-Careers"
BASE_URL = "https://careers.a-star.edu.sg"
SEARCH_URL = f"{BASE_URL}/search/"


def main() -> None:
    parser = argparse.ArgumentParser(description="Search A*STAR Careers jobs")
    add_shared_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    headless = resolve_headless(args)
    query = args.query or ""
    max_pages = args.max_pages or 1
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

        # Build search URL with query parameter
        search_url = f"{SEARCH_URL}?searchResultView=LIST&q={query.replace(' ', '+')}"
        info(f"Navigating to {search_url}")
        page.goto(search_url, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(2000)

        # Check for cookie banner and accept
        cookie_accept = page.query_selector(
            "button:has-text('Accept All'), button:has-text('Accept'), button:has-text('Allow')"
        )
        if cookie_accept:
            try:
                cookie_accept.click()
                page.wait_for_timeout(1000)
                info("Cookie banner accepted")
            except Exception as e:
                err(f"Cookie banner click failed: {e}")

        # Extract result count
        result_count_text = page.inner_text("body")
        result_count = 0
        count_match = re.search(
            r"(\d+)\s+to\s+\d+\s+of\s+(\d+)\s+results", result_count_text, re.IGNORECASE
        )
        if count_match:
            result_count = int(count_match.group(2))
        info(f"Found {result_count} results")

        # Extract job cards
        job_cards = page.query_selector_all("li[data-testid='jobCard']")
        info(f"Found {len(job_cards)} job cards on page")

        out = SearchOutput(
            portal=PORTAL,
            query=query,
            filters_requested=filters_req,
            filters_applied={},
            filters_unsupported={
                k: "A*STAR SuccessFactors portal does not expose this filter via URL params"
                for k in filters_req
            },
            pagination={"pages_scanned": 0, "has_more": False},
            warnings=[],
        )

        for idx, card in enumerate(job_cards):
            if idx >= 20:  # Limit per page
                break

            title_el = card.query_selector("a.jobCardTitle")
            title = title_el.inner_text().strip() if title_el else None
            href = title_el.get_attribute("href") if title_el else None

            # Extract other card info from text
            card_text = card.inner_text()
            req_id = None
            req_match = re.search(r"Requisition ID(\d+)", card_text)
            if req_match:
                req_id = req_match.group(1)

            job_url = normalize_url(href, BASE_URL) if href else None

            out.add_result(
                JobResult(
                    title=title,
                    company="A*STAR",
                    location="Singapore",
                    job_url=job_url,
                    source_id=req_id,
                    search_rank=idx + 1,
                )
            )

        # Check pagination for has_more
        has_more = result_count > len(out.results)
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
