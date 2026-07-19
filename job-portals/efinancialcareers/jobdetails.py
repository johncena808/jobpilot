"""eFinancialCareers job detail extraction.

Usage:
    python jobdetails.py --url "https://www.efinancialcareers.sg/jobs/..." --headless
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from shared import (
    DetailOutput, add_detail_args, emit_json, err,
    resolve_headless, launch_browser, close_browser, clean_text,
)

PORTAL = "eFinancialCareers"


def extract_detail(page) -> dict:
    """Extract structured job details from an eFinancialCareers detail page."""
    page.wait_for_timeout(3000)
    body = page.locator("body").inner_text()

    # Cloudflare check
    if "cloudflare" in page.title().lower() or "Just a moment" in body[:200]:
        return {"blocked": True, "body": body}

    lines = [l.strip() for l in body.split("\n") if l.strip()]

    title = ""
    company = ""
    location = ""
    description_lines = []
    in_description = False
    raw_sections = {}
    current_section = None
    section_content = []

    for line in lines:
        # Detect key sections
        if line in ("Company Description", "Job Description", "Job ID",
                     "More jobs from the company", "MORE JOBS LIKE THIS",
                     "About Us", "Jobseekers", "Create a Job Alert",
                     "Search Jobs", "MORE JOBS FROM", "Sign in / Register",
                     "For Recruiters", "Jobs", "News", "Community", "Companies"):
            if current_section and section_content:
                raw_sections[current_section] = "\n".join(section_content)
            current_section = line
            section_content = []
            in_description = False
            continue

        # Title is usually the first prominent line near the top
        if not title and line and not any(x in line for x in
            ["Sign in", "Jobs", "News", "Community", "Companies", "For Recruiters"]):
            # The job title is often the second non-nav line
            pass

        if current_section == "Job Description":
            description_lines.append(line)

    # Extract title from h1 or prominent text
    try:
        title_el = page.locator("h1").first
        if title_el.count():
            title = title_el.inner_text().strip()
    except Exception:
        pass

    # Extract company - often after title before location
    # Try finding it in the body structure
    for i, line in enumerate(lines):
        if title and line == title and i + 1 < len(lines):
            company = lines[i + 1] if i + 1 < len(lines) else ""
            break

    # Try structured extraction
    company_el = page.locator("[class*='company'], [class*='Company'], span.font-body-2.company-name").first
    if company_el.count():
        company = company_el.inner_text().strip()

    location_el = page.locator("[class*='location'], li.icon-location span").first
    if location_el.count():
        location = location_el.inner_text().strip()

    job_id = None
    for line in lines:
        m = re.search(r"Job ID\s*[:\s]*(\d+)", line)
        if m:
            job_id = m.group(1)
            break

    description = "\n".join(description_lines) if description_lines else None

    # Collect all sections
    if current_section and section_content:
        raw_sections[current_section] = "\n".join(section_content)

    return {
        "blocked": False,
        "title": title or None,
        "company": company or None,
        "location": location or None,
        "description": description or body[:2000] if not description else description,
        "source_id": job_id,
        "raw_sections": raw_sections,
        "body": body,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Get eFinancialCareers job details")
    add_detail_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    p, browser, context, page = launch_browser(headless=resolve_headless(args))
    try:
        page.goto(args.url, wait_until="domcontentloaded", timeout=60000)
        result = extract_detail(page)

        if result.get("blocked"):
            out = DetailOutput(
                portal=PORTAL, job_url=args.url, canonical_url=args.url,
                warnings=["Detail page blocked by Cloudflare protection"],
            )
        else:
            out = DetailOutput(
                portal=PORTAL,
                job_url=args.url,
                canonical_url=page.url,
                source_id=result.get("source_id"),
                title=result.get("title"),
                company=result.get("company"),
                location=result.get("location"),
                description=result.get("description"),
                raw_sections=result.get("raw_sections", {}),
                warnings=[] if result.get("title") else ["Could not extract full detail content"],
            )
        emit_json(out.to_dict())

    except Exception as exc:
        err(f"Detail extraction failed: {exc}")
        sys.exit(1)
    finally:
        close_browser(p, browser, context)


if __name__ == "__main__":
    main()
