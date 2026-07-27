"""Export structured details from one Thoughtworks Careers job posting to stdout.

Usage:
    python jobdetails.py --url "https://www.thoughtworks.com/careers/jobs/..." [--headed|--headless]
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
    clean_text,
    emit_json,
    err,
    info,
    resolve_headless,
)

PORTAL = "Thoughtworks-Careers"


def extract_detail(page) -> dict:
    """Extract job detail from the current Thoughtworks detail page."""
    return page.evaluate("""() => {
        const r = {};
        
        // Title
        r.title = document.querySelector('h1')?.innerText?.trim() || null;
        
        // Body text and lines
        const body = document.body.innerText;
        const lines = body.split('\\n').map(l => l.trim()).filter(l => l);
        r.lines = lines.slice(0, 100);
        
        // Structured data (JSON-LD)
        const scripts = document.querySelectorAll('script[type="application/ld+json"]');
        r.jsonLd = Array.from(scripts).map(s => {
            try { return JSON.parse(s.textContent); } catch(e) { return null; }
        }).filter(Boolean);
        
        // Sections
        const sections = {};
        const sectionKeywords = [
            'Job Description', 'Qualifications', 'Requirements', 'Responsibilities',
            'Job responsibilities', 'Job qualifications',
            'About the Role', 'About You', 'What we offer', 'Benefits',
            'Location', 'About Us', 'Company', "What we're looking for",
            'How we work', 'Professional Development', 'Inclusion and Diversity',
            'Apply', 'Additional Information'
        ];
        let currentSec = 'header';
        for (let i = 0; i < lines.length; i++) {
            const line = lines[i];
            if (sectionKeywords.includes(line)) {
                currentSec = line;
                sections[currentSec] = '';
            } else if (sections[currentSec] !== undefined) {
                sections[currentSec] += (sections[currentSec] ? '\\n' : '') + line;
            }
        }
        r.sections = sections;
        
        // Headings
        r.headings = Array.from(document.querySelectorAll('h1,h2,h3,h4')).slice(0,15).map(h => h.innerText.trim());
        
        // Meta tags/badges
        r.metaItems = Array.from(document.querySelectorAll('[class*="meta"] li, [class*="tag"], [class*="badge"], [class*="label"]'))
            .slice(0, 10).map(el => el.innerText.trim());
        
        return r;
    }""")


def main() -> None:
    parser = argparse.ArgumentParser(description="Get Thoughtworks Careers job details")
    add_detail_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    headless = resolve_headless(args)

    p = None
    browser = None
    context = None
    try:
        info(f"Launching browser (headless={headless})")
        p = sync_playwright().start()
        browser = p.chromium.launch(
            headless=headless,
            args=["--no-sandbox", "--disable-blink-features=AutomationControlled"],
        )
        context = browser.new_context(
            viewport={"width": 1440, "height": 900},
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/125.0.0.0 Safari/537.36"
            ),
        )
        page = context.new_page()

        info(f"Navigating to {args.url}")
        page.goto(args.url, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(3000)

        # Accept cookie banner
        try:
            cookie_btn = page.locator("#onetrust-accept-btn-handler")
            if cookie_btn.count():
                cookie_btn.click()
                page.wait_for_timeout(500)
        except Exception:
            pass

        payload = extract_detail(page)
        info("Detail extraction complete")

        sections = payload.get("sections", {})
        description = (sections.get("Job Description") or 
                      sections.get("About the Role") or 
                      sections.get("header") or None)
        requirements_text = (sections.get("Qualifications") or 
                            sections.get("Requirements") or 
                            sections.get("What we're looking for") or 
                            sections.get("About You") or None)
        benefits_text = sections.get("Benefits") or sections.get("What we offer") or None

        # Try to get location from JSON-LD
        location = None
        company = None
        date_posted = None
        for ld in payload.get("jsonLd", []):
            if isinstance(ld, dict):
                if ld.get("name"):
                    if not payload.get("title"):
                        pass  # title already extracted
                if ld.get("hiringOrganization"):
                    company = ld["hiringOrganization"].get("name") or company
                if ld.get("jobLocation"):
                    loc_data = ld["jobLocation"]
                    if isinstance(loc_data, dict):
                        location = loc_data.get("address", {}).get("addressLocality") or location
                    elif isinstance(loc_data, str):
                        location = loc_data
                if ld.get("datePosted"):
                    date_posted = ld["datePosted"]

        out = DetailOutput(
            portal=PORTAL,
            job_url=args.url,
            canonical_url=args.url,
            source_id=None,
            title=clean_text(payload.get("title")),
            company=clean_text(company) or "Thoughtworks",
            location=clean_text(location),
            employment_type=None,
            work_arrangement=None,
            date_posted=date_posted,
            salary=None,
            description=clean_text(description),
            responsibilities=[],
            requirements=[requirements_text] if requirements_text else [],
            preferred_qualifications=[],
            benefits=[benefits_text] if benefits_text else [],
            application_method=None,
            application_url=None,
            company_description=clean_text(sections.get("About Us") or sections.get("Company")),
            raw_sections=sections if sections else {},
            metadata={
                "headings": payload.get("headings", []),
                "meta_items": payload.get("metaItems", []),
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
