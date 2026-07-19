"""Export structured details from one Michael Page job posting to stdout.

Usage:
    python jobdetails.py --url "https://www.michaelpage.com.sg/job-detail/..." [--headed|--headless]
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

PORTAL = "Michael-Page"


def extract_detail(page) -> dict:
    """Extract job detail from the current detail page."""
    return page.evaluate("""() => {
        const r = {};
        
        // Title
        r.title = document.querySelector('h1')?.innerText?.trim() || null;
        
        // Body text and lines for section parsing
        const lines = document.body.innerText.split('\\n').map(l => l.trim()).filter(l => l);
        r.allLines = lines;
        
        // Company name from "About Our Client" section
        let company = null;
        for (let i = 0; i < lines.length; i++) {
            if (lines[i].includes('About Our Client') && i + 1 < lines.length) {
                const next = lines[i+1];
                const dotIdx = next.indexOf('.');
                company = dotIdx > 0 ? next.substring(0, dotIdx + 1) : next;
                break;
            }
        }
        r.company = company;
        
        // Extract sections
        const sections = {};
        const sectionHeaders = [
            'About Our Client', 'Job Description', 'The Successful Applicant',
            "What's on Offer", 'Job summary'
        ];
        let currentSec = 'header';
        for (let i = 0; i < lines.length; i++) {
            const line = lines[i];
            if (sectionHeaders.includes(line)) {
                currentSec = line;
                sections[currentSec] = '';
            } else if (sections[currentSec] !== undefined) {
                sections[currentSec] += (sections[currentSec] ? '\\n' : '') + line;
            }
        }
        r.sections = sections;
        
        // Source ID from title or meta
        const titleMatch = document.title.match(/JN-([^\\s|]+)/i);
        r.sourceId = titleMatch ? titleMatch[0].trim() : null;
        
        // Location from meta areas
        const locEl = document.querySelector('.job-location, [class*="location"], [class*="meta"]');
        r.location = locEl ? locEl.innerText.trim() : null;
        
        // Salary
        const salEl = document.querySelector('.job-salary, [class*="salary"], [class*="pay"]');
        r.salary = salEl ? salEl.innerText.trim() : null;
        
        // Contract type
        const ctypeEl = document.querySelector('.job-contract-type, [class*="contract"], [class*="type"]');
        r.contractType = ctypeEl ? ctypeEl.innerText.trim() : null;
        
        return r;
    }""")


def main() -> None:
    parser = argparse.ArgumentParser(description="Get Michael Page job details")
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

        # Accept cookie banner if present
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
        description = sections.get("Job Description") or sections.get("header") or None
        requirements_text = sections.get("The Successful Applicant") or None
        benefits_text = sections.get("What's on Offer") or None

        out = DetailOutput(
            portal=PORTAL,
            job_url=args.url,
            canonical_url=args.url,
            source_id=payload.get("sourceId"),
            title=clean_text(payload.get("title")),
            company=clean_text(payload.get("company")),
            location=clean_text(payload.get("location")),
            employment_type=clean_text(payload.get("contractType")),
            work_arrangement=None,
            date_posted=None,
            salary=clean_text(payload.get("salary")),
            description=clean_text(description),
            responsibilities=[],
            requirements=[requirements_text] if requirements_text else [],
            preferred_qualifications=[],
            benefits=[benefits_text] if benefits_text else [],
            application_method=None,
            application_url=None,
            company_description=clean_text(sections.get("About Our Client")),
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
