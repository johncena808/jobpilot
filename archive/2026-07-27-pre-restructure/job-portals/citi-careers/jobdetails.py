"""Export structured details from one Citi Careers job posting to stdout.

Usage:
    python jobdetails.py --url "https://jobs.citi.com/job/..." [--headed|--headless]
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

PORTAL = "Citi-Careers"


def main() -> None:
    parser = argparse.ArgumentParser(description="Get Citi Careers job details")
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

        # Accept cookies if present
        cookie_btn = page.query_selector("#system-ialert-button, button:has-text('Accept All Cookies')")
        if cookie_btn:
            try:
                cookie_btn.click()
                page.wait_for_timeout(1000)
                info("Cookie banner accepted")
            except Exception:
                pass

        # Extract title from h1
        title = None
        title_el = page.query_selector("h1.job-title-heading, h1")
        if title_el:
            title = title_el.inner_text().strip()

        # Extract meta items
        company = "Citi"
        location = None
        employment_type = None
        source_id = None
        date_posted = None
        application_url = None

        # Check for meta items in the detail page
        meta_items = page.query_selector_all(".job-facet, [class*='job-detail'] li, .job-meta dd")
        meta_texts = [m.inner_text().strip() for m in meta_items if m.inner_text().strip()]

        for text in meta_texts:
            if "location" in text.lower() and not location:
                location = text
            elif any(t in text.lower() for t in ["type", "shift"]) and not employment_type:
                employment_type = text

        # Extract description
        description = None
        desc_el = page.query_selector(".job-description, [class*='description'], #job-description")
        if desc_el:
            description = desc_el.inner_text().strip()

        # Apply button
        apply_btn = page.query_selector("a.job-apply.top, a[class*='apply'], button[class*='apply']")
        if apply_btn:
            application_method = "External"
            application_url = apply_btn.get_attribute("href")

        # Source ID from URL
        job_id_match = re.search(r"/(\d+)$", args.url)
        if job_id_match:
            source_id = job_id_match.group(1)

        # Try to get structured data from meta sections
        raw_sections = {}
        if description:
            current_section = "description"
            raw_sections[current_section] = description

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
            application_method="External" if application_url else None,
            application_url=application_url,
            raw_sections=raw_sections,
            metadata={"meta_items": meta_texts},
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
