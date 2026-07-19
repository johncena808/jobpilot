"""Export structured details from one Hays Singapore job posting to stdout.

Usage:
    python jobdetails.py --url "https://www.hays.com.sg/job-detail/..." [--headed|--headless]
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

PORTAL = "Hays"


def main() -> None:
    parser = argparse.ArgumentParser(description="Get Hays Singapore job details")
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
        page.wait_for_timeout(3000)

        canonical_url = page.url

        # Accept cookies if present
        cookie_btn = page.query_selector(
            "button:has-text('Accept All'), #onetrust-accept-btn-handler, "
            "button:has-text('Accept Cookies')"
        )
        if cookie_btn:
            try:
                cookie_btn.click()
                page.wait_for_timeout(1000)
                info("Cookie banner accepted")
            except Exception:
                pass

        # Title
        title = None
        title_el = page.query_selector("h1, .job-details h3, [class*='job-title']")
        if title_el:
            title = title_el.inner_text().strip()

        # Extract meta fields from job-summary
        meta_fields = {}
        dt_elements = page.query_selector_all(".job-summary dl dt")
        dd_elements = page.query_selector_all(".job-summary dl dd")
        for dt, dd in zip(dt_elements, dd_elements):
            key = dt.inner_text().strip().rstrip(":")
            value = dd.inner_text().strip()
            if key and value:
                meta_fields[key] = value

        # Map meta fields to standard fields
        location = meta_fields.get("Location")
        salary = meta_fields.get("Pay")
        employment_type = meta_fields.get("Job Type")
        source_id = meta_fields.get("Ref")

        # Company
        company = "Hays (Recruitment Agency)"
        # Try to get company info from text if available
        company_info = meta_fields.get("Industry")

        # Description
        description = None
        desc_el = page.query_selector(
            ".job-description, .job-details, [class*='description'], "
            "main, [role='main']"
        )
        if desc_el:
            description = desc_el.inner_text().strip()

        # Parse sections from description
        raw_sections = {}
        if description:
            current_section = "description"
            lines = description.split("\n")
            section_headers = [
                "About Our Client", "Job Description", "The Successful Applicant",
                "What's on Offer", "About", "Requirements", "Qualifications",
                "Responsibilities", "Benefits",
            ]
            for line in lines:
                stripped = line.strip()
                if stripped.rstrip(":") in section_headers or stripped in section_headers:
                    current_section = stripped.rstrip(":")
                    raw_sections[current_section] = ""
                elif current_section and current_section in raw_sections:
                    raw_sections[current_section] += stripped + "\n"

        # Extract apply URL
        application_url = None
        apply_btn = page.query_selector("a[class*='apply'], button[class*='apply'], a:has-text('Apply Now')")
        if apply_btn:
            application_url = apply_btn.get_attribute("href")

        out = DetailOutput(
            portal=PORTAL,
            job_url=args.url,
            canonical_url=canonical_url,
            source_id=source_id,
            title=title,
            company=company,
            location=location,
            employment_type=employment_type,
            salary=salary,
            description=description,
            application_method="External" if application_url else None,
            application_url=application_url,
            company_description=company_info,
            raw_sections=raw_sections,
            metadata=meta_fields,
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
