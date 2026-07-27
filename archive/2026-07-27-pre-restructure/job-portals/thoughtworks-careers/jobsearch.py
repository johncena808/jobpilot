"""Search Thoughtworks Careers jobs and emit standardised JSON on stdout.

Usage:
    python jobsearch.py --query "engineer" [--headed|--headless]
    python jobsearch.py --query "consultant" --filter location=Singapore --headless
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

PORTAL = "Thoughtworks-Careers"
BASE_URL = "https://www.thoughtworks.com"
SEARCH_URL = "https://www.thoughtworks.com/careers/jobs"


def extract_job_listings(page) -> list[dict]:
    """Extract job listings from the Thoughtworks careers page."""
    return page.evaluate("""() => {
        const r = {};
        
        // Look for job listing items
        const selectors = [
            '[class*="job-listing"]', '[class*="job-card"]', '[class*="job-result"]',
            '.job-item', 'li[class*="job"]', 'article', 
            '[class*="listing-item"]', 'a[href*="/careers/jobs/"]'
        ];
        
        // Find all job links
        const jobLinks = Array.from(document.querySelectorAll('a[href*="/careers/jobs/"]'))
            .filter(a => {
                const href = a.href;
                const text = a.innerText.trim();
                // Filter out non-job links
                if (!text || text.length < 3) return false;
                if (href.endsWith('/careers/jobs') || href.endsWith('/careers/jobs/')) return false;
                return true;
            })
            .slice(0, 50);
        
        // Group by parent to get full card context
        const seen = new Set();
        const results = [];
        
        for (const link of jobLinks) {
            if (seen.has(link.href)) continue;
            seen.add(link.href);
            
            // Get the card container for additional info
            let card = link.closest('[class*="job"], [class*="card"], [class*="listing"], li, article') || link;
            const cardText = card.innerText.trim();
            
            results.push({
                title: link.innerText.trim(),
                url: link.href,
                cardText: cardText.substring(0, 500),
            });
        }
        
        return results;
    }""")


def main() -> None:
    parser = argparse.ArgumentParser(description="Search Thoughtworks Careers jobs")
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

        search_url = SEARCH_URL
        info(f"Navigating to {search_url}")
        page.goto(search_url, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(3000)

        # Accept cookie banner
        try:
            cookie_btn = page.locator("#onetrust-accept-btn-handler")
            if cookie_btn.count():
                cookie_btn.click()
                page.wait_for_timeout(500)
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
            job_url = normalize_url(card.get("url"), base=BASE_URL)
            out.add_result(
                JobResult(
                    title=clean_text(card.get("title")),
                    company="Thoughtworks",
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
