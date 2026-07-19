"""Export structured details from one PERSOL Singapore job posting to stdout.

Usage:
    python jobdetails.py --url "https://jobs.persolsingapore.com/job/..." [--headed|--headless]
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

PORTAL = "PERSOL-Singapore"


def extract_detail(page) -> dict:
    """Extract job detail from the current detail page."""
    return page.evaluate("""() => {
        const r = {};
        
        // Title
        r.title = document.querySelector('h1')?.innerText?.trim() || null;
        
        // Body lines for section analysis
        const lines = document.body.innerText.split('\\n').map(l => l.trim()).filter(l => l);
        
        // Find sections
        const sections = {};
        const sectionKeywords = [
            'Job Description', 'Requirements', 'Qualifications', 'Responsibilities',
            'About the Role', 'About You', 'What we offer', 'Benefits',
            'Job Requirements', 'Key Responsibilities', 'The Role',
            'Company Description', 'About the Company', 'About Us',
            'Location', 'Salary', 'Work Type', 'Employment Type',
            'Additional Information', 'How to Apply'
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
        
        // Company
        const companyEl = document.querySelector('[class*="company"], [class*="employer"], .job-company, [class*="organization"]');
        r.company = companyEl ? companyEl.innerText.trim() : null;
        
        // Description container
        const descEl = document.querySelector('.job-description, .description, [class*="job-body"], article, main, [class*="content"]');
        r.description = descEl ? descEl.innerText.trim().substring(0, 2000) : null;
        
        // Meta info
        r.lines = lines.slice(0, 80);
        r.headings = Array.from(document.querySelectorAll('h1,h2,h3,h4')).slice(0, 15).map(h => h.innerText.trim());
        
        return r;
    }""")


def main() -> None:
    parser = argparse.ArgumentParser(description="Get PERSOL Singapore job details")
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

        payload = extract_detail(page)
        info("Detail extraction complete")

        sections = payload.get("sections", {})
        description = (payload.get("description") or 
                      sections.get("Job Description") or 
                      sections.get("The Role") or 
                      sections.get("header") or None)
        requirements_text = (sections.get("Requirements") or 
                            sections.get("Qualifications") or 
                            sections.get("Job Requirements") or 
                            sections.get("Key Responsibilities") or None)
        benefits_text = sections.get("Benefits") or sections.get("What we offer") or None

        out = DetailOutput(
            portal=PORTAL,
            job_url=args.url,
            canonical_url=args.url,
            source_id=None,
            title=clean_text(payload.get("title")),
            company=clean_text(payload.get("company")),
            location=None,
            employment_type=None,
            work_arrangement=None,
            date_posted=None,
            salary=None,
            description=clean_text(description),
            responsibilities=[],
            requirements=[requirements_text] if requirements_text else [],
            preferred_qualifications=[],
            benefits=[benefits_text] if benefits_text else [],
            application_method=None,
            application_url=None,
            company_description=clean_text(sections.get("Company Description") or 
                                          sections.get("About the Company") or 
                                          sections.get("About Us")),
            raw_sections=sections if sections else {},
            metadata={},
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
