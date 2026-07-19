"""Export structured details from one CIMB Careers job posting to stdout.

Usage:
    python jobdetails.py --url "https://ejox.fa.ap1.oraclecloud.com/..." [--headed|--headless]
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

PORTAL = "CIMB-Careers"


def main() -> None:
    parser = argparse.ArgumentParser(description="Get CIMB Careers job details")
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

        # Title from h1
        title = None
        title_el = page.query_selector("h1")
        if title_el:
            title = title_el.inner_text().strip()

        # Company name
        company = "CIMB"

        # Location from various possible selectors
        location = None
        loc_el = page.query_selector(
            "[class*='location'], [data-automation-id*='location'], "
            ".job-location, span:has-text('Singapore')"
        )
        if loc_el:
            location = loc_el.inner_text().strip()

        # Extract description from main content
        description = None
        desc_el = page.query_selector(
            "main, [role='main'], .description, .job-description, "
            "[data-automation-id*='description'], article"
        )
        if desc_el:
            description = desc_el.inner_text().strip()
        else:
            body = page.query_selector("body")
            if body:
                text = body.inner_text()
                # Try to find description text
                lines = [l.strip() for l in text.split("\n") if l.strip()]
                description = "\n".join(lines[:100])

        # Try to parse sections from description
        raw_sections = {}
        if description:
            # Oracle Cloud pages often have "Responsibilities", "Requirements" sections
            section_patterns = [
                "Job Description", "Responsibilities", "Requirements",
                "Qualifications", "About", "Benefits",
            ]
            current_section = "intro"
            for line in description.split("\n"):
                line_stripped = line.strip()
                if line_stripped in section_patterns:
                    current_section = line_stripped
                    raw_sections[current_section] = ""
                elif current_section in raw_sections:
                    raw_sections[current_section] += line_stripped + "\n"

        # Extract source_id from URL
        source_id = None
        job_id_match = re.search(r"/job/(\d+)", args.url)
        if job_id_match:
            source_id = job_id_match.group(1)

        out = DetailOutput(
            portal=PORTAL,
            job_url=args.url,
            canonical_url=canonical_url,
            source_id=source_id,
            title=title,
            company=company,
            location=location,
            description=description,
            raw_sections=raw_sections,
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
