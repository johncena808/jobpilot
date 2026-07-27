"""Extract details from one Tech in Asia job posting and output standardized result.

Usage:
    python jobdetails.py --url "https://www.techinasia.com/jobs/..."
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))  # shared module
from datetime import datetime, timezone

from shared import (
    DetailOutput,
    add_detail_args,
    emit_json,
    err,
    resolve_headless,
)

from tech_in_asia_common import (
    extract_job_description_text,
    extract_required_skills,
    launch_browser,
    parse_detail_summary_lines,
)


def extract_details(page) -> dict:
    """Extract all detail fields from a Tech in Asia job listing page.

    Returns a flat dict consumed by main() for mapping into DetailOutput.
    """
    title = page.locator("h1").first.inner_text().strip()
    body_text = page.locator("body").inner_text()
    summary = parse_detail_summary_lines(body_text, title)

    company_link = page.locator("a[href*='/companies/']").first
    company_url = company_link.get_attribute("href") if company_link.count() else None
    if company_url and company_url.startswith("/"):
        company_url = "https://www.techinasia.com" + company_url

    apply_link = page.locator("a[href*='/apply?']").first
    apply_url = apply_link.get_attribute("href") if apply_link.count() else None
    if apply_url and apply_url.startswith("/"):
        apply_url = "https://www.techinasia.com" + apply_url

    related_jobs = page.evaluate(
        """
        () => Array.from(document.querySelectorAll("a[href*='/jobs/']"))
          .map((el) => ({
            title: (el.innerText || '').trim(),
            url: el.getAttribute('href')
          }))
          .filter((item) => item.title && item.url && /\\/jobs\\/[0-9a-f-]+$/i.test(item.url) && !/^APPLY FOR JOB$/i.test(item.title))
          .slice(0, 10)
        """
    )

    description = extract_job_description_text(page)
    skills = extract_required_skills(page)

    return {
        "source": "Tech in Asia Jobs",
        "captured_at": datetime.now(timezone.utc).isoformat(),
        "url": page.url,
        "title": title,
        "company": summary["company"] or None,
        "company_url": company_url,
        "location": summary["location"],
        "salary": summary["salary"],
        "date_created": summary["date_created"],
        "last_updated": summary["last_updated"],
        "function": summary["function"],
        "employment_type": summary["employment_type"],
        "experience": summary["experience"],
        "vacancies": summary["vacancies"],
        "description": description,
        "required_skills": skills,
        "apply_url": apply_url,
        "related_jobs": related_jobs,
        "body_text": body_text,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    add_detail_args(parser, default_portal="Tech in Asia Jobs")
    args = parser.parse_args()

    headed = not resolve_headless(args)
    playwright, browser, context, page = launch_browser(headed)
    try:
        page.goto(args.url, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(5500)
        payload = extract_details(page)

        out = DetailOutput(
            portal="Tech in Asia Jobs",
            job_url=args.url,
            source_id=payload.get("url"),
            title=payload.get("title"),
            company=payload.get("company"),
            location=payload.get("location"),
            employment_type=payload.get("employment_type"),
            date_posted=payload.get("date_created"),
            salary=payload.get("salary"),
            description=payload.get("description"),
            requirements=payload.get("required_skills", []) or [],
            application_url=payload.get("apply_url"),
            metadata={
                "last_updated": payload.get("last_updated"),
                "function": payload.get("function"),
                "experience": payload.get("experience"),
                "vacancies": payload.get("vacancies"),
                "company_url": payload.get("company_url"),
                "related_jobs": payload.get("related_jobs"),
            },
        )

        emit_json(out.to_dict())
    except Exception as exc:
        err(f"Detail extraction failed: {exc}")
        sys.exit(1)
    finally:
        context.close()
        browser.close()
        playwright.stop()


if __name__ == "__main__":
    main()
