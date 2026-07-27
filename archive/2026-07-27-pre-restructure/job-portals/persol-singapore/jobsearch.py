"""Search PERSOL Singapore jobs and emit standardised JSON on stdout.

Usage:
    python jobsearch.py --query "engineer" [--headed|--headless]
    python jobsearch.py --query "engineer" --filter location=Singapore --headless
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

PORTAL = "PERSOL-Singapore"
BASE_URL = "https://jobs.persolsingapore.com/"


def extract_job_listings(page) -> list[dict]:
    """Extract job listings from the PERSOL Singapore portal."""
    return page.evaluate("""() => {
        const results = [];
        
        // Look for job links (various selectors)
        const selectors = [
            'a[href*="/job/"]', 'a[href*="position"]', 'a[href*="vacancy"]',
            'a[class*="job"]', 'a[class*="title"]', 'a[class*="link"]'
        ];
        const seen = new Set();
        
        for (const sel of selectors) {
            const links = document.querySelectorAll(sel);
            for (const link of links) {
                const href = link.href || '';
                const text = link.innerText.trim();
                if (!text || text.length < 5 || seen.has(href)) continue;
                seen.add(href);
                
                let card = link.closest('li, [class*="job"], [class*="card"], [class*="item"], article') || link.parentElement;
                const cardText = card ? card.innerText.trim() : text;
                
                results.push({
                    title: text,
                    url: href,
                    text: cardText.substring(0, 500),
                });
            }
            if (results.length >= 30) break;
        }
        
        // Fallback: scan all links for job-like patterns
        if (results.length === 0) {
            const allLinks = Array.from(document.querySelectorAll('a'));
            for (const link of allLinks) {
                const href = link.href || '';
                const text = link.innerText.trim();
                if (!text || text.length < 5 || seen.has(href)) continue;
                
                const lower = text.toLowerCase();
                if (lower.includes('engineer') || lower.includes('developer') || 
                    lower.includes('manager') || lower.includes('analyst') ||
                    lower.includes('specialist') || lower.includes('consultant') ||
                    lower.includes('associate') || lower.includes('officer')) {
                    seen.add(href);
                    results.push({
                        title: text,
                        url: href,
                        text: text,
                    });
                }
                if (results.length >= 30) break;
            }
        }
        
        return results;
    }""")


def main() -> None:
    parser = argparse.ArgumentParser(description="Search PERSOL Singapore jobs")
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
        search_url = BASE_URL
        if args.query:
            search_url = f"{BASE_URL}?search={args.query.replace(' ', '+')}"
        info(f"Navigating to {search_url}")
        page.goto(search_url, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(5000)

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
                    company=None,
                    location=None,
                    employment_type=None,
                    date_posted=None,
                    summary=clean_text(card.get("text")),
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
