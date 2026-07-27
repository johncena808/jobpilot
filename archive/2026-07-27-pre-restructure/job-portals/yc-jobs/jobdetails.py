"""Export structured details from one YC Jobs posting to stdout.

Usage:
    python jobdetails.py --url "https://www.workatastartup.com/jobs/..." [--headed|--headless]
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

PORTAL = "YC-Jobs"
BASE_URL = "https://www.workatastartup.com"


def wait_for_detail_ready(page) -> None:
    """Wait for React-rendered detail content."""
    try:
        page.wait_for_function(
            "() => document.body.innerText.length > 100 && !document.body.innerText.includes('Loading')",
            timeout=15000,
        )
    except Exception:
        pass
    page.wait_for_timeout(3000)


def extract_detail(page) -> dict:
    """Extract job detail from the current YC Jobs detail page (text-based for React apps)."""
    return page.evaluate("""() => {
        const r = {};
        
        // Title from h1
        r.title = document.querySelector('h1')?.innerText?.trim() || document.title || null;
        
        // Body text
        const body = document.body.innerText;
        const lines = body.split('\\n').map(l => l.trim()).filter(l => l);
        r.allLines = lines;
        
        // Find key sections from visible text
        const sections = {};
        const sectionKeywords = [
            'About The Team', 'What You Will Do', "What You'll Do", 'What You Will Bring',
            "What You'll Bring", 'Qualifications', 'Requirements', 'Responsibilities',
            'About the Role', 'About You', 'What we offer', 'Benefits',
            'About the Company', 'About Us', 'Who We Are', 'The Role',
            'Location', 'Salary', 'Equity', 'Apply', 'Job Description',
            'Who we are', 'Why join us', 'Culture', 'Perks', 'Tech Stack',
            'We value', 'Qualities we look for', 'Other jobs at',
            'About', 'The Team'
        ];
        let currentSec = 'header';
        for (let i = 0; i < lines.length; i++) {
            const line = lines[i];
            const matches = sectionKeywords.filter(k => line.startsWith(k) || line === k);
            if (matches.length > 0) {
                currentSec = matches[0];
                sections[currentSec] = '';
            } else if (sections[currentSec] !== undefined) {
                sections[currentSec] += (sections[currentSec] ? '\\n' : '') + line;
            }
        }
        r.sections = sections;
        
        // Headings
        r.headings = Array.from(document.querySelectorAll('h1,h2,h3,h4')).slice(0, 20).map(h => h.innerText.trim());
        
        // Extract meta from the first ~15 lines (usually contains location, type, etc.)
        r.metaLines = lines.slice(1, 15);
        
        // Company info - often after "About" header
        let company = null;
        for (let i = 0; i < lines.length; i++) {
            const l = lines[i];
            if (l.startsWith('About ') && !l.startsWith('About The') && !l.startsWith('About the')) {
                company = l.replace('About ', '').trim();
                break;
            }
        }
        r.company = company;
        
        // Find salary mention
        const salaryLine = lines.find(l => 
            l.includes('$') && (l.includes('k') || l.includes('K') || l.includes('salary') || l.includes('compensation') || l.includes('equity'))
        );
        r.salary = salaryLine || null;
        
        // Find location/type info (usually early lines after title)
        const earlyLines = lines.slice(1, 10);
        r.earlyMeta = earlyLines;
        
        return r;
    }""")


def main() -> None:
    parser = argparse.ArgumentParser(description="Get YC Jobs job details")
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
        page.goto(args.url, wait_until="domcontentloaded", timeout=60000)
        wait_for_detail_ready(page)

        payload = extract_detail(page)
        info("Detail extraction complete")

        sections = payload.get("sections", {})
        description = (sections.get("What You Will Do") or 
                      sections.get("What You'll Do") or 
                      sections.get("Job Description") or 
                      sections.get("The Role") or 
                      None)
        requirements_text = (sections.get("What You Will Bring") or 
                            sections.get("What You'll Bring") or 
                            sections.get("Qualifications") or 
                            sections.get("Requirements") or 
                            sections.get("Qualities we look for") or 
                            sections.get("We value") or 
                            None)
        benefits_text = sections.get("Benefits") or sections.get("What we offer") or None

        # Extract location and employment type from meta lines
        early_meta = payload.get("earlyMeta") or []
        location = None
        employment_type = None
        work_arrangement = None
        for line in early_meta:
            lower = line.lower()
            if "/ remote" in lower or "remote" in lower:
                work_arrangement = "Remote"
                # Location is usually the part before "/ Remote"
                parts = line.split("/")
                if len(parts) >= 1 and not parts[0].lower().strip().startswith("remote"):
                    location = parts[0].strip()
            elif "full-time" in lower or "full time" in lower:
                employment_type = "Full-time"
            elif "part-time" in lower or "part time" in lower:
                employment_type = "Part-time"
            elif "contract" in lower:
                employment_type = "Contract"
            if not location and not any(x in lower for x in ["remote", "full-time", "part-time", "contract"]):
                if "," in line or any(c in line for c in ["/", "-"]):
                    pass  # skip complex lines

        # Company name - try from sections or early text
        company = payload.get("company")
        if not company:
            # Look in sections
            for key in sections:
                if key.startswith("About ") and not key.startswith("About The") and not key.startswith("About the"):
                    company = key.replace("About ", "").strip()
                    break

        out = DetailOutput(
            portal=PORTAL,
            job_url=args.url,
            canonical_url=args.url,
            source_id=None,
            title=clean_text(payload.get("title")),
            company=clean_text(company),
            location=clean_text(location),
            employment_type=clean_text(employment_type or None),
            work_arrangement=clean_text(work_arrangement),
            date_posted=None,
            salary=clean_text(payload.get("salary")),
            description=clean_text(description or sections.get("header")),
            responsibilities=[],
            requirements=[requirements_text] if requirements_text else [],
            preferred_qualifications=[],
            benefits=[benefits_text] if benefits_text else [],
            application_method=None,
            application_url=None,
            company_description=clean_text(sections.get("About the Company") or 
                                          sections.get("About Us") or 
                                          sections.get("Who We Are") or
                                          sections.get("About")),
            raw_sections=sections if sections else {},
            metadata={
                "headings": payload.get("headings", []),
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
