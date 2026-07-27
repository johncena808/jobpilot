"""Search Indeed Singapore jobs and emit standardised JSON on stdout.

Usage:
    python jobsearch.py --query "software engineer" [--headed|--headless]
    python jobsearch.py --query "engineer" --headless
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
    emit_json,
    err,
    info,
    normalize_url,
    parse_filters,
    resolve_headless,
)
from indeed_common import (
    DEFAULT_LOCATION,
    accept_cookie_banner,
    build_search_url,
    create_context,
    extract_search_results,
    launch_browser as common_launch,
    wait_ready,
)

PORTAL = "Indeed-Singapore"


def main() -> None:
    parser = argparse.ArgumentParser(description="Search Indeed Singapore jobs")
    add_shared_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    headless = resolve_headless(args)
    filters_req = parse_filters(args.filters_arg, args.filters)

    # Extract location from filters; default to Singapore
    location = filters_req.pop("location", DEFAULT_LOCATION)

    filters_applied: dict[str, str] = {}
    filters_unsupported: dict[str, str] = {}

    if location:
        filters_applied["location"] = location

    for k, v in filters_req.items():
        filters_unsupported[k] = "Portal does not expose this filter via automated interface"

    p, browser, context, page = None, None, None, None
    try:
        info(f"Launching browser (headless={headless})")
        p = sync_playwright().start()
        browser = common_launch(p, headless=headless)
        context = create_context(browser)
        page = context.new_page()

        search_url = build_search_url(args.query, location)
        info(f"Navigating to {search_url}")
        page.goto(search_url, wait_until="domcontentloaded", timeout=60000)
        wait_ready(page)
        accept_cookie_banner(page)
        wait_ready(page)

        raw = extract_search_results(page, args.query, location)
        raw_results = raw.get("results", [])
        info(f"Extracted {len(raw_results)} results")

        out = SearchOutput(
            portal=PORTAL,
            query=args.query,
            filters_requested={**filters_applied, **filters_unsupported},
            filters_applied=filters_applied,
            filters_unsupported=filters_unsupported,
            pagination={"pages_scanned": 1, "has_more": False},
            warnings=[],
        )

        for idx, card in enumerate(raw_results):
            job_url = normalize_url(card.get("url"), base="https://sg.indeed.com")
            out.add_result(
                JobResult(
                    title=card.get("title"),
                    job_url=job_url,
                    source_id=card.get("job_id"),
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
