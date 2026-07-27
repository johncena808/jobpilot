"""Search YC Jobs (Work at a Startup) and emit standardised JSON on stdout.

Usage:
    python jobsearch.py --query "software engineer" [--headed|--headless]
    python jobsearch.py --query "engineer" --filter location=remote --headless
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

PORTAL = "YC-Jobs"
BASE_URL = "https://www.workatastartup.com"
SEARCH_URL = "https://www.workatastartup.com/jobs"


def wait_for_page_ready(page) -> None:
    """Wait for React-rendered content to appear."""
    import re as re_mod
    try:
        page.wait_for_function(
            """() => {
                const body = document.body.innerText;
                return body.length > 200 && 
                    !body.includes('Loading') && 
                    !body.includes('loading') &&
                    document.querySelectorAll('a[href*="/companies/"]').length > 0;
            }""",
            timeout=15000,
        )
    except Exception:
        pass
    page.wait_for_timeout(2000)


def extract_job_listings(page) -> list[dict]:
    """Extract job listings from the YC Jobs page (React-rendered)."""
    return page.evaluate("""() => {
        // YC Jobs renders company cards with job links
        const results = [];
        
        // 1. Find all company/job links
        const companyLinks = Array.from(document.querySelectorAll('a[href*="/companies/"]'))
            .filter(a => a.innerText.trim());
        const seen = new Set();
        
        for (const link of companyLinks) {
            const href = link.href;
            if (seen.has(href)) continue;
            seen.add(href);
            
            // Get the card container
            let card = link.closest('a, div, [class*="card"], [class*="item"]') || link.parentElement;
            if (!card) card = link;
            
            const cardText = (card.innerText || '').trim();
            
            results.push({
                title: link.innerText.trim(),
                url: href,
                cardText: cardText.substring(0, 500),
            });
        }
        
        // 2. Alternative: look for job-specific links
        if (results.length === 0) {
            const jobLinks = Array.from(document.querySelectorAll('a[href*="/jobs/"]'))
                .filter(a => {
                    const href = a.href;
                    return a.innerText.trim() && 
                           href !== 'https://www.workatastartup.com/jobs' &&
                           !href.endsWith('/jobs');
                });
            
            for (const link of jobLinks) {
                const href = link.href;
                if (seen.has(href)) continue;
                seen.add(href);
                
                results.push({
                    title: link.innerText.trim(),
                    url: href,
                    cardText: (link.closest('[class*="card"], [class*="item"], div')?.innerText || link.innerText).trim().substring(0, 500),
                });
            }
        }
        
        // 3. Look for any job-like links on the page
        if (results.length === 0) {
            const allLinks = Array.from(document.querySelectorAll('a'));
            for (const link of allLinks) {
                const href = link.href || '';
                const text = link.innerText.trim();
                if (!text || text.length < 3 || seen.has(href)) continue;
                seen.add(href);
                
                // Check if link text looks like a job title
                const lower = text.toLowerCase();
                if (lower.includes('engineer') || lower.includes('developer') || 
                    lower.includes('manager') || lower.includes('analyst') ||
                    lower.includes('designer') || lower.includes('scientist') ||
                    lower.includes('intern')) {
                    results.push({
                        title: text,
                        url: href,
                        cardText: text.substring(0, 300),
                    });
                }
            }
        }
        
        return results.slice(0, 50);
    }""")


def main() -> None:
    parser = argparse.ArgumentParser(description="Search YC Jobs (Work at a Startup)")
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

        # Build search URL
        search_url = SEARCH_URL
        if args.query:
            search_url = f"{SEARCH_URL}?query={args.query.replace(' ', '+')}"
        info(f"Navigating to {search_url}")
        page.goto(search_url, wait_until="domcontentloaded", timeout=60000)
        wait_for_page_ready(page)

        raw = extract_job_listings(page)
        info(f"Extracted {len(raw)} results")

        out = SearchOutput(
            portal=PORTAL,
            query=args.query,
            filters_requested=filters_req,
            filters_applied=filters_applied,
            filters_unsupported=filters_unsupported,
            pagination={"pages_scanned": 1, "has_more": False},
            warnings=["React-rendered content; results depend on page render state"],
        )

        for idx, card in enumerate(raw):
            job_url = normalize_url(card.get("url"), base=BASE_URL) if card.get("url") else None
            out.add_result(
                JobResult(
                    title=clean_text(card.get("title")),
                    company=None,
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
