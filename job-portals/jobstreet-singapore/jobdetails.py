"""JobStreet Singapore job detail extraction.

Usage:
    python jobdetails.py --url "https://sg.jobstreet.com/job/..." --headless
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

PORTAL = "JobStreet-Singapore"


def extract_detail(page) -> dict:
    """Extract structured job details from a JobStreet detail page."""
    page.wait_for_timeout(5000)
    body = page.locator("body").inner_text()

    # Cloudflare check
    title = page.title().lower()
    if "just a moment" in title or len(body) < 500:
        return {"blocked": True, "body_length": len(body)}

    lines = [l.strip() for l in body.split("\n") if l.strip()]

    # Extract title
    title = None
    title_el = page.locator("h1").first
    if title_el.count():
        title = title_el.inner_text().strip()

    # Extract via data-automation attributes
    company = None
    comp_el = page.locator("[data-automation='advertiser-name']").first
    if comp_el.count():
        company = comp_el.inner_text().strip()

    location = None
    loc_el = page.locator("[data-automation='location']").first
    if loc_el.count():
        location = loc_el.inner_text().strip()

    salary = None
    sal_el = page.locator("[data-automation='salary']").first
    if sal_el.count():
        salary = sal_el.inner_text().strip()

    # Extract sections from body text
    raw_sections = {}
    current_section = "body"
    section_lines = []

    section_heads = [
        "Job description", "Requirements", "Responsibilities", "About the role",
        "About you", "Benefits", "What you'll do", "What we're looking for",
        "Key Responsibilities", "Key Requirements", "Qualifications",
        "Skills and Experience", "Additional Information",
        "About the company", "Perks and Benefits", "Working rights",
        "Company overview", "Job Description",
    ]

    for line in lines:
        is_head = any(line.lower().startswith(kw.lower()) for kw in section_heads)
        if is_head:
            if current_section and section_lines:
                raw_sections[current_section] = "\n".join(section_lines)
            current_section = line
            section_lines = []
        else:
            section_lines.append(line)

    if current_section and section_lines:
        raw_sections[current_section] = "\n".join(section_lines)

    description = None
    for head_key in ["Job description", "Job Description", "About the role", "Responsibilities"]:
        if head_key in raw_sections:
            description = raw_sections[head_key]
            break

    requirements_text = None
    for req_key in ["Requirements", "Key Requirements", "What we're looking for"]:
        if req_key in raw_sections:
            requirements_text = raw_sections[req_key]
            break

    return {
        "blocked": False,
        "title": title,
        "company": company,
        "location": location,
        "salary": salary,
        "description": description,
        "raw_sections": raw_sections,
        "body": body,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Get JobStreet Singapore job details")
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
                title=result.get("title"),
                company=result.get("company"),
                location=result.get("location"),
                salary=result.get("salary"),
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
