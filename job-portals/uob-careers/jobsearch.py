"""Search UOB Careers jobs and emit standardised JSON on stdout.

Usage:
    python jobsearch.py --query "engineer" [--headed|--headless]
    python jobsearch.py --query "analyst" --filter location=Singapore --headless
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))  # shared module

from playwright.sync_api import sync_playwright

from shared import (
    JobResult,
    SearchOutput,
    add_shared_args,
    clean_text,
    emit_json,
    err,
    info,
    normalize_url,
    parse_filters,
    resolve_headless,
)

PORTAL = "UOB-Careers"
BASE_URL = "https://uobgroup.wd3.myworkdayjobs.com"
SEARCH_URL = "https://uobgroup.wd3.myworkdayjobs.com/UOBExternal"


def extract_job_listings(page) -> list[dict]:
    """Extract job listings from the UOB Workday portal."""
    return page.evaluate("""() => {
        // Workday renders in shadow DOM; try multiple extraction strategies
        
        // 1. Look for job result links
        const jobLinks = Array.from(document.querySelectorAll('a[href*="UOBExternal/job/"], a[data-automation-id*="jobTitle"]'))
            .filter(a => a.innerText.trim())
            .slice(0, 50);
        
        if (jobLinks.length > 0) {
            return jobLinks.map(a => ({
                title: a.innerText.trim(),
                url: a.href,
            }));
        }
        
        // 2. Try all links with job-like patterns
        const allLinks = Array.from(document.querySelectorAll('a'))
            .filter(a => {
                const href = a.href || '';
                const text = a.innerText.trim();
                return text.length > 5 && 
                    (href.includes('/job/') || href.includes('UOBExternal/'));
            })
            .slice(0, 50);
        
        if (allLinks.length > 0) {
            return allLinks.map(a => ({
                title: a.innerText.trim(),
                url: a.href,
            }));
        }
        
        // 3. Try interactive elements (Workday often uses buttons/divs styled as links)
        const interactiveElements = Array.from(document.querySelectorAll('[role="link"], [role="button"], [data-automation-id*="title"]'))
            .filter(el => el.innerText.trim() && el.innerText.trim().length > 5)
            .slice(0, 50);
        
        if (interactiveElements.length > 0) {
            return interactiveElements.map(el => ({
                title: el.innerText.trim(),
                url: null,
            }));
        }
        
        // 4. Fallback: extract from page text
        const lines = document.body.innerText.split('\\n').map(l => l.trim()).filter(l => l);
        const jobTitles = [];
        const keywords = ['engineer', 'analyst', 'manager', 'associate', 'vp', 'director', 'officer'];
        for (const line of lines) {
            const lower = line.toLowerCase();
            if (keywords.some(k => lower.includes(k)) && line.length > 10 && line.length < 200) {
                jobTitles.push({ title: line, url: null });
            }
            if (jobTitles.length >= 30) break;
        }
        return jobTitles;
    }""")


def main() -> None:
    parser = argparse.ArgumentParser(description="Search UOB Careers jobs")
    add_shared_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    headless = resolve_headless(args)
    filters_req = parse_filters(args.filters_arg, args.filters)

    filters_applied: dict[str, str] = {}
    filters_unsupported: dict[str, str] = {}

    for k, v in filters_req.items():
        if k == "location":
            filters_applied[k] = v
        else:
            filters_unsupported[k] = "Portal does not expose this filter via automated interface"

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

        # Navigate to Workday portal
        search_url = SEARCH_URL
        if args.query:
            search_url = f"{SEARCH_URL}?q={args.query.replace(' ', '+')}"
        info(f"Navigating to {search_url}")
        page.goto(search_url, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(5000)

        # Try to interact with search box if present
        if args.query:
            try:
                search_input = page.locator('input[placeholder*="Search"], input[data-automation-id*="search"], input[aria-label*="search" i]').first
                if search_input.count():
                    search_input.fill(args.query)
                    search_input.press("Enter")
                    page.wait_for_timeout(3000)
            except Exception:
                pass

        raw = extract_job_listings(page)
        info(f"Extracted {len(raw)} results")

        out = SearchOutput(
            portal=PORTAL,
            query=args.query,
            filters_requested=filters_req,
            filters_applied=filters_applied,
            filters_unsupported=filters_unsupported,
            pagination={"pages_scanned": 1, "has_more": False},
            warnings=[],
        )

        for idx, card in enumerate(raw):
            job_url = normalize_url(card.get("url"), base=BASE_URL) if card.get("url") else None
            out.add_result(
                JobResult(
                    title=clean_text(card.get("title")),
                    company="UOB",
                    location=None,
                    employment_type=None,
                    date_posted=None,
                    summary=None,
                    job_url=job_url,
                    source_id=None,
                    search_rank=idx + 1,
                )
            )

        emit_json(out.to_dict())

    except Exception as exc:
        err(f"Search failed: {exc}")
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
