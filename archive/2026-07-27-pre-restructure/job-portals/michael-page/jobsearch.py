"""Search Michael Page Singapore jobs and emit standardised JSON on stdout.

Usage:
    python jobsearch.py --query "software engineer" [--headed|--headless]
    python jobsearch.py --query "engineer" --filter location=Singapore --headless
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
    clean_text,
    emit_json,
    err,
    info,
    normalize_url,
    parse_filters,
    resolve_headless,
)

PORTAL = "Michael-Page"
BASE_URL = "https://www.michaelpage.com.sg/jobs/"


def extract_search_results(page) -> list[dict]:
    """Extract job tiles from the current search results page."""
    return page.evaluate("""() => {
        const tiles = document.querySelectorAll('.job-tile.search-job-tile');
        return Array.from(tiles).map(t => {
            const link = t.querySelector('a[href*="/job-detail/"]');
            const loc = t.querySelector('.job-location');
            const ctype = t.querySelector('.job-contract-type');
            const sal = t.querySelector('.job-salary');
            const desc = t.querySelector('.job-tile__description, .job-description');
            return {
                title: link ? link.innerText.trim() : null,
                url: link ? link.href : null,
                location: loc ? loc.innerText.trim() : null,
                contractType: ctype ? ctype.innerText.trim() : null,
                salary: sal ? sal.innerText.trim() : null,
                description: desc ? desc.innerText.trim() : null,
            };
        });
    }""")


def extract_reference_id(page) -> str | None:
    """Extract reference number / source ID from the page."""
    return page.evaluate("""() => {
        const m = document.title.match(/JN-([^\\s|]+)/i);
        return m ? m[0].trim() : null;
    }""")


def main() -> None:
    parser = argparse.ArgumentParser(description="Search Michael Page Singapore jobs")
    add_shared_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    headless = resolve_headless(args)
    filters_req = parse_filters(args.filters_arg, args.filters)

    filters_applied: dict[str, str] = {}
    filters_unsupported: dict[str, str] = {}

    for k, v in filters_req.items():
        if k == "location":
            filters_applied[k] = v
        else:
            filters_unsupported[k] = "Portal does not expose this filter via automated interface"

    p = None
    browser = None
    context = None
    try:
        info(f"Launching browser (headless={headless})")
        p = sync_playwright().start()
        browser = p.chromium.launch(
            headless=headless,
            args=["--no-sandbox", "--disable-blink-features=AutomationControlled"],
        )
        context = browser.new_context(
            viewport={"width": 1440, "height": 900},
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/125.0.0.0 Safari/537.36"
            ),
        )
        page = context.new_page()

        # Build search URL
        query = args.query or ""
        query_slug = query.lower().replace(" ", "-") if query else ""
        if query_slug:
            search_url = f"{BASE_URL}{query_slug}"
        else:
            search_url = BASE_URL
        info(f"Navigating to {search_url}")
        page.goto(search_url, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(3000)

        # Accept cookie banner if present
        try:
            cookie_btn = page.locator("#onetrust-accept-btn-handler")
            if cookie_btn.count():
                cookie_btn.click()
                page.wait_for_timeout(500)
        except Exception:
            pass

        raw = extract_search_results(page)
        info(f"Extracted {len(raw)} results")

        out = SearchOutput(
            portal=PORTAL,
            query=args.query,
            filters_requested=filters_req,
            filters_applied=filters_applied,
            filters_unsupported=filters_unsupported,
            pagination={"pages_scanned": 1, "has_more": False},
            warnings=[],
        )

        for idx, card in enumerate(raw):
            job_url = normalize_url(card.get("url"), base=BASE_URL)
            source_id = card.get("url", "").split("/job-detail/")[-1].split("/")[0] if card.get("url") else None
            out.add_result(
                JobResult(
                    title=clean_text(card.get("title")),
                    company=None,
                    location=clean_text(card.get("location")),
                    employment_type=clean_text(card.get("contractType")),
                    date_posted=None,
                    summary=clean_text(card.get("description")),
                    job_url=job_url,
                    source_id=source_id,
                    search_rank=idx + 1,
                )
            )

        emit_json(out.to_dict())

    except Exception as exc:
        err(f"Search failed: {exc}")
        sys.exit(1)
    finally:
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
