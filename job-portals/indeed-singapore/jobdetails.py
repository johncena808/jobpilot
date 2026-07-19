"""Export structured details from one Indeed Singapore job posting to stdout.

Usage:
    python jobdetails.py --url "https://sg.indeed.com/viewjob?jk=..." [--headed|--headless]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))  # shared module

from playwright.sync_api import sync_playwright

from shared import (
    DetailOutput,
    add_detail_args,
    emit_json,
    err,
    info,
    resolve_headless,
)
from indeed_common import (
    accept_cookie_banner,
    create_context,
    extract_job_detail,
    launch_browser as common_launch,
    wait_ready,
)

PORTAL = "Indeed-Singapore"


def main() -> None:
    parser = argparse.ArgumentParser(description="Get Indeed Singapore job details")
    add_detail_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    headless = resolve_headless(args)

    p, browser, context, page = None, None, None, None
    try:
        info(f"Launching browser (headless={headless})")
        p = sync_playwright().start()
        browser = common_launch(p, headless=headless)
        context = create_context(browser)
        page = context.new_page()

        info(f"Navigating to {args.url}")
        page.goto(args.url, wait_until="domcontentloaded", timeout=60000)
        wait_ready(page)
        accept_cookie_banner(page)
        wait_ready(page)

        payload = extract_job_detail(page)
        info("Detail extraction complete")

        out = DetailOutput(
            portal=PORTAL,
            job_url=payload.get("url", args.url),
            canonical_url=payload.get("url", args.url),
            source_id=None,
            title=payload.get("h1") or payload.get("title"),
            company=None,
            location=None,
            employment_type=None,
            work_arrangement=None,
            date_posted=None,
            salary=None,
            description=payload.get("body_excerpt"),
            responsibilities=[],
            requirements=[],
            preferred_qualifications=[],
            benefits=[],
            application_method=None,
            application_url=None,
            company_description=None,
            raw_sections={},
            metadata={
                "has_job_details_section": payload.get("has_job_details_section"),
                "has_apply_on_company_site": payload.get("has_apply_on_company_site"),
                "has_report_job": payload.get("has_report_job"),
                "buttons": payload.get("buttons"),
                "top_lines": payload.get("top_lines"),
            },
            warnings=[],
        )
        emit_json(out.to_dict())

    except Exception as exc:
        err(f"Detail extraction failed: {exc}")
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
