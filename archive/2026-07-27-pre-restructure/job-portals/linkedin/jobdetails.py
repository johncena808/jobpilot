"""Export structured details from one LinkedIn job posting to stdout.

Usage:
    python jobdetails.py --url "https://www.linkedin.com/jobs/view/..." [--headed|--headless]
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

PORTAL = "LinkedIn"


def main() -> None:
    parser = argparse.ArgumentParser(description="Get LinkedIn job details")
    add_detail_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    headless = resolve_headless(args)

    p, browser, context, page = None, None, None, None
    try:
        info(f"Launching browser (headless={headless})")
        p = sync_playwright().start()
        browser = p.chromium.launch(
            headless=headless,
            args=["--disable-blink-features=AutomationControlled"],
        )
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

        # Normalize URL to clean /jobs/view/NNN/ format
        clean_url = args.url
        job_id_match = re.search(r"/jobs/view/(\d+)", args.url)
        if job_id_match:
            clean_url = f"https://www.linkedin.com/jobs/view/{job_id_match.group(1)}/"

        info(f"Navigating to {clean_url}")
        page.goto(clean_url, wait_until="domcontentloaded", timeout=60000)

        try:
            page.wait_for_selector(".top-card-layout__title, .topcard__content", timeout=15000)
            info("Job detail loaded")
        except Exception:
            info("Job detail sections not found, waiting for load")
            page.wait_for_timeout(3000)

        page.wait_for_timeout(2000)

        # Accept cookies if present
        cookie_btn = page.query_selector(
            "button:has-text('Accept'), button:has-text('Accept All'), "
            "button:has-text('Allow'), button:has-text('Yes')"
        )
        if cookie_btn:
            try:
                cookie_btn.click()
                page.wait_for_timeout(1000)
                info("Cookie banner accepted")
            except Exception:
                pass

        canonical_url = page.url

        # Check for sign-in wall
        sign_in_wall = page.query_selector(
            "div:has-text('Sign in to see'), div:has-text('Create a free account'), "
            "div:has-text('Sign in to view')"
        )

        # Title
        title = None
        title_el = page.query_selector(
            "h1.top-card-layout__title, .top-card-layout__title, "
            ".topcard__title, h1"
        )
        if title_el:
            title = title_el.inner_text().strip()

        # Company
        company = None
        company_el = page.query_selector(
            ".topcard__org-name-link, [class*='topcard__org-name'], "
            ".topcard__flavor, a[href*='/company/']"
        )
        if company_el:
            company = company_el.inner_text().strip()

        # Location
        location = None
        location_el = page.query_selector(
            ".topcard__flavor--bullet, [class*='topcard__flavor--bullet']"
        )
        if location_el:
            location = location_el.inner_text().strip()
        else:
            # Location might be inline in the top card
            loc = page.query_selector(
                ".top-card-layout__first-subline, .topcard__content :nth-child(2)"
            )
            if loc:
                location = loc.inner_text().strip()

        # Extract job criteria (seniority, employment type, job function, industries)
        criteria_items = page.query_selector_all(".description__job-criteria-item")
        criteria_features = {}
        employment_type = None
        work_arrangement = None
        for item in criteria_items:
            feature_el = item.query_selector(".description__job-criteria-subheader")
            value_el = item.query_selector(".description__job-criteria-text")
            if feature_el and value_el:
                feature = feature_el.inner_text().strip()
                value = value_el.inner_text().strip()
                criteria_features[feature] = value
                if "employment" in feature.lower():
                    employment_type = value
                elif "seniority" in feature.lower():
                    pass  # Not mapped to standard fields directly
                elif "job function" in feature.lower():
                    pass

        # Work arrangement might be in metadata
        meta_el = page.query_selector(".top-card-layout__first-subline, .topcard__content")
        meta_text = meta_el.inner_text() if meta_el else None
        if meta_text:
            for term in ["On-site", "Remote", "Hybrid"]:
                if term.lower() in meta_text.lower():
                    work_arrangement = term
                    break

        # Description
        description = None
        desc_el = page.query_selector(
            ".description__text, .show-more-less-html__markup, "
            "[class*='description'], article"
        )
        if desc_el:
            description = desc_el.inner_text().strip()
        else:
            # Fallback: try to get text from the main job content area
            main = page.query_selector("main, [role='main'], article")
            if main:
                description = main.inner_text().strip()

        # Try to parse sections from description
        raw_sections = {}
        if description:
            current = "description"
            for line in description.split("\n"):
                stripped = line.strip()
                if stripped.rstrip(":") in [
                    "About the job", "About the role", "Responsibilities",
                    "Requirements", "Qualifications", "Minimum Qualifications",
                    "Preferred Qualifications", "Benefits", "About Us",
                    "Job Description", "What you'll do", "Who you are",
                ]:
                    current = stripped.rstrip(":")
                    raw_sections[current] = ""
                elif current in raw_sections:
                    raw_sections[current] += stripped + "\n"

        # Source ID from URL
        source_id = None
        if job_id_match:
            source_id = job_id_match.group(1)

        # Date posted from time element
        date_posted = None
        date_el = page.query_selector("time")
        if date_el:
            date_posted = date_el.get_attribute("datetime")

        # Application method
        application_method = None
        application_url = None
        apply_btn = page.query_selector(
            "button:has-text('Apply'), a:has-text('Apply'), "
            "a[class*='apply'], button[class*='apply']"
        )
        if apply_btn:
            application_method = apply_btn.inner_text().strip()
            application_url = apply_btn.get_attribute("href")

        warnings = []
        if sign_in_wall:
            warnings.append("Sign-in wall may be blocking some content")

        out = DetailOutput(
            portal=PORTAL,
            job_url=args.url,
            canonical_url=canonical_url,
            source_id=source_id,
            title=title,
            company=company,
            location=location,
            employment_type=employment_type,
            work_arrangement=work_arrangement,
            date_posted=date_posted,
            description=description,
            application_method=application_method,
            application_url=application_url,
            raw_sections=raw_sections,
            metadata={"criteria": criteria_features},
            warnings=warnings,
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
