"""Export structured details from one A*STAR Careers job posting to stdout.

Usage:
    python jobdetails.py --url "https://careers.a-star.edu.sg/default/job/..." [--headed|--headless]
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
    DetailOutput,
    add_detail_args,
    emit_json,
    err,
    info,
    resolve_headless,
)

PORTAL = "A*STAR-Careers"


def main() -> None:
    parser = argparse.ArgumentParser(description="Get A*STAR Careers job details")
    add_detail_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    headless = resolve_headless(args)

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

        info(f"Navigating to {args.url}")
        page.goto(args.url, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(2000)

        canonical_url = page.url

        # Extract title from h1
        title = None
        title_el = page.query_selector("h1")
        if title_el:
            title = title_el.inner_text().strip()

        # Extract meta fields from joblayouttoken
        meta = {}
        meta_labels = page.query_selector_all(".joblayouttoken-label")
        meta_values = page.query_selector_all(".joblayouttoken .rtltextaligneligible")
        for label_el, value_el in zip(meta_labels, meta_values):
            label = label_el.inner_text().strip().rstrip(":")
            value = value_el.inner_text().strip()
            if label and value:
                meta[label] = value

        # Extract job title from meta if available
        if not title and "Job Title" in meta:
            title = meta["Job Title"]

        # Source ID from meta or URL
        source_id = meta.get("Requisition ID")
        if not source_id:
            req_match = re.search(r"/(\d+)-en_GB", args.url)
            if req_match:
                source_id = req_match.group(1)

        # Company
        company = "A*STAR"

        # Location
        location = meta.get("Job Location") or meta.get("Location", "Singapore")

        # Employment type
        employment_type = meta.get("Employment Type")

        # Date posted
        date_posted = meta.get("Posting Start Date")

        # Description - main content area
        description = None
        desc_parts = []
        # Look for the main content
        main_content = page.query_selector("main, [role='main'], .jobdescription, .job-description, .content")
        if main_content:
            desc_parts.append(main_content.inner_text().strip())
        else:
            # Fallback: get body text and filter out nav/sidebar
            body = page.query_selector("body")
            if body:
                desc_parts.append(body.inner_text().strip())

        if desc_parts:
            description = "\n\n".join(desc_parts)

        # Try to parse sections
        raw_sections = {}
        for label_el in meta_labels:
            label = label_el.inner_text().strip().rstrip(":")
            if label:
                # Find the corresponding value element
                parent = label_el.evaluate_handle("el => el.closest('.joblayouttoken')")
                if parent:
                    value_el = parent.as_element().query_selector(".rtltextaligneligible")
                    if value_el:
                        raw_sections[label] = value_el.inner_text().strip()

        out = DetailOutput(
            portal=PORTAL,
            job_url=args.url,
            canonical_url=canonical_url,
            source_id=source_id,
            title=title,
            company=company,
            location=location,
            employment_type=employment_type,
            date_posted=date_posted,
            description=description,
            raw_sections=raw_sections,
            metadata=meta,
            warnings=[],
        )

        emit_json(out.to_dict())

    except Exception as exc:
        err(f"Detail extraction failed: {exc}")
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
