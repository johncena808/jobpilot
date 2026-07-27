"""Export structured details from one UOB Careers job posting to stdout.

Usage:
    python jobdetails.py --url "https://uobgroup.wd3.myworkdayjobs.com/UOBExternal/job/..." [--headed|--headless]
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

PORTAL = "UOB-Careers"

def extract_detail(page) -> dict:
    """Extract job detail from the UOB Workday detail page."""
    return page.evaluate("""() => {
        const r = {};
        
        // Title - try multiple selectors, avoid generic page titles like "Careers"
        const titleSelectors = [
            'h1[data-automation-id*="title"]',
            '[data-automation-id*="jobTitle"]',
            '[data-automation-id*="title"]',
            'h1'
        ];
        let title = null;
        for (const sel of titleSelectors) {
            const el = document.querySelector(sel);
            if (el) {
                const text = el.innerText.trim();
                if (text && text !== 'Careers' && text !== 'Jobs' && text.length > 5) {
                    title = text;
                    break;
                }
            }
        }
        // Fallback: look for the job title in headings (skip generic ones)
        if (!title) {
            const headings = Array.from(document.querySelectorAll('h1,h2,h3'));
            for (const h of headings) {
                const text = h.innerText.trim();
                if (text && text !== 'Careers' && text !== 'Jobs' && text !== 'About Us' && text.length > 5) {
                    title = text;
                    break;
                }
            }
        }
        r.title = title;
        
        // Body text for section parsing
        const body = document.body.innerText;
        const lines = body.split('\\n').map(l => l.trim()).filter(l => l);
        r.lines = lines.slice(0, 100);
        
        // Sections
        const sections = {};
        const sectionKeywords = [
            'Job Description', 'Qualifications', 'Requirements', 'Responsibilities',
            'About the Role', 'About You', 'What we offer', 'Benefits',
            'Location', 'About Us', 'Company', "Who we're looking for",
            "What you'll do", "What you'll bring", 'Your role',
            'Additional Information', 'How to Apply',
            'Job Summary', 'Key Responsibilities', 'Key Requirements'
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
        
        // Find labels and values (Workday pattern)
        r.labels = Array.from(document.querySelectorAll('[class*="label"], dt, [data-automation-id*="label"]'))
            .slice(0, 20).map(el => el.innerText.trim());
        r.values = Array.from(document.querySelectorAll('[class*="value"], dd, [data-automation-id*="value"], [data-automation-id*="text"]'))
            .slice(0, 20).map(el => el.innerText.trim());
        
        // Headings
        r.headings = Array.from(document.querySelectorAll('h1,h2,h3,h4,h5,h6,[role="heading"]'))
            .slice(0, 15).map(h => h.innerText.trim());
        
        return r;
    }""")


def main() -> None:
    parser = argparse.ArgumentParser(description="Get UOB Careers job details")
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
        page.wait_for_timeout(5000)

        payload = extract_detail(page)
        info("Detail extraction complete")

        sections = payload.get("sections", {})
        description = (sections.get("Job Description") or 
                      sections.get("Job Summary") or 
                      sections.get("About the Role") or 
                      sections.get("What you'll do") or 
                      sections.get("Your role") or 
                      sections.get("header") or None)
        requirements_text = (sections.get("Qualifications") or 
                            sections.get("Requirements") or 
                            sections.get("Key Requirements") or
                            sections.get("What you'll bring") or 
                            sections.get("About You") or
                            sections.get("Who we're looking for") or None)
        benefits_text = sections.get("Benefits") or sections.get("What we offer") or None

        out = DetailOutput(
            portal=PORTAL,
            job_url=args.url,
            canonical_url=args.url,
            source_id=None,
            title=clean_text(payload.get("title")),
            company="UOB",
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
            company_description=clean_text(sections.get("About Us") or sections.get("Company")),
            raw_sections=sections if sections else {},
            metadata={
                "headings": payload.get("headings", []),
                "labels": payload.get("labels", []),
                "values": payload.get("values", []),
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
