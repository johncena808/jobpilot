"""Export structured details from one MyCareersFuture job posting to stdout.

Usage:
    python jobdetails.py --url "https://www.mycareersfuture.gov.sg/job/..." [--headed|--headless]
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from playwright.sync_api import Page, sync_playwright

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))  # shared module

from shared import (
    DetailOutput,
    add_detail_args,
    emit_json,
    err,
    resolve_headless,
)

PORTAL = "MyCareersFuture"


def read(page: Page, test_id: str) -> str | None:
    node = page.locator(f'[data-testid="{test_id}"]').first
    return node.inner_text().strip() if node.count() else None


def extract_details(page: Page) -> dict[str, Any]:
    skills = [x.strip() for x in page.locator('[data-testid="skills-needed"] label').all_inner_texts() if x.strip()]
    return {
        "source": PORTAL,
        "captured_at": datetime.now(timezone.utc).isoformat(),
        "url": page.url,
        "company": read(page, "company-hire-info"),
        "title": read(page, "job-details-info-job-title"),
        "job_post_id": read(page, "job-details-info-job-post-id"),
        "location": read(page, "job-details-info-location-map"),
        "employment_type": read(page, "job-details-info-employment-type"),
        "seniority": read(page, "job-details-info-seniority"),
        "experience": read(page, "job-details-info-min-experience"),
        "job_categories": read(page, "job-details-info-job-categories"),
        "salary": read(page, "salary-range"),
        "salary_type": read(page, "salary-type"),
        "applications": read(page, "job-details-info-num-of-applications"),
        "last_posted": read(page, "job-details-info-last-posted-date"),
        "closing_date": read(page, "job-details-info-job-expiry-date"),
        "description": read(page, "description-content"),
        "skills": skills,
        "company_about": read(page, "company-info-write-up"),
        "requires_login_to_apply": bool(page.locator('[data-testid="require-login"]').count()),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Get MyCareersFuture job details")
    add_detail_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    headless = resolve_headless(args)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        context = browser.new_context(viewport={"width": 1440, "height": 1000})
        try:
            page = context.pages[0] if context.pages else context.new_page()
            page.goto(args.url, wait_until="domcontentloaded", timeout=60000)
            page.wait_for_timeout(4500)

            payload = extract_details(page)

            out = DetailOutput(
                portal=PORTAL,
                job_url=args.url,
                canonical_url=args.url,
                source_id=payload.get("job_post_id"),
                title=payload.get("title"),
                company=payload.get("company"),
                location=payload.get("location"),
                employment_type=payload.get("employment_type"),
                work_arrangement=None,
                date_posted=payload.get("last_posted"),
                salary=payload.get("salary"),
                description=payload.get("description"),
                responsibilities=[],
                requirements=payload.get("skills") or [],
                preferred_qualifications=[],
                benefits=[],
                application_method=None,
                application_url=None,
                company_description=payload.get("company_about"),
                raw_sections={},
                metadata={
                    "seniority": payload.get("seniority"),
                    "experience": payload.get("experience"),
                    "job_categories": payload.get("job_categories"),
                    "salary_type": payload.get("salary_type"),
                    "applications": payload.get("applications"),
                    "closing_date": payload.get("closing_date"),
                    "requires_login_to_apply": payload.get("requires_login_to_apply"),
                },
                warnings=[],
            )
            emit_json(out.to_dict())

        except Exception as exc:
            err(f"Detail extraction failed: {exc}")
            sys.exit(1)
        finally:
            context.close()
            browser.close()


if __name__ == "__main__":
    main()
