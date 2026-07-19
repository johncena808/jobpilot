"""Search LinkedIn Jobs and emit standardised JSON on stdout.

Usage:
    python jobsearch.py --query "software engineer" [--headed|--headless]
    python jobsearch.py --query "engineer" --filter location=Singapore --headless --max-pages 1
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))  # shared module

from playwright.sync_api import sync_playwright

from shared import (
    JobResult,
    SearchOutput,
    add_shared_args,
    emit_json,
    err,
    info,
    normalize_url,
    parse_filters,
    resolve_headless,
)

PORTAL = "LinkedIn"
SITE = "https://www.linkedin.com"
SEARCH_URL = f"{SITE}/jobs/search/"


def main() -> None:
    parser = argparse.ArgumentParser(description="Search LinkedIn jobs")
    add_shared_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    headless = resolve_headless(args)
    query = args.query or ""
    filters_req = parse_filters(args.filters_arg, args.filters)

    p, browser, context, page = None, None, None, None
    try:
        info(f"Launching browser (headless={headless})")
        p = sync_playwright().start()

        # Use an ephemeral browser context for reproducible, profile-free runs.
        browser = p.chromium.launch(
            headless=headless,
            args=["--disable-blink-features=AutomationControlled"],
        )
        context = browser.new_context(
            viewport={"width": 1440, "height": 900},
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/126.0.0.0 Safari/537.36"
            ),
        )
        page = context.new_page()
        page.set_default_timeout(30000)

        # Build search URL with keyword
        search_url = f"{SEARCH_URL}?keywords={query.replace(' ', '+')}"
        location_filter = filters_req.get("location", "Singapore")
        if location_filter:
            search_url += f"&location={location_filter.replace(' ', '+')}"

        info(f"Navigating to {search_url}")
        page.goto(search_url, wait_until="domcontentloaded", timeout=60000)

        # Wait for results to load - LinkedIn loads JS-heavy content
        try:
            page.wait_for_selector(".jobs-search__results-list", timeout=15000)
            info("Search results loaded")
        except Exception:
            info("Search results list selector not found, trying alternative")

        page.wait_for_timeout(3000)

        # Accept cookies if present
        cookie_btn = page.query_selector(
            "button:has-text('Accept'), button:has-text('Accept All'), "
            "button:has-text('Allow'), button:has-text('Yes')"
        )
        if cookie_btn:
            try:
                cookie_btn.click()
                page.wait_for_timeout(1000)
                info("Cookie banner accepted")
            except Exception as e:
                err(f"Cookie click failed: {e}")

        # Check if we got a sign-in wall
        sign_in_prompt = page.query_selector(
            "div:has-text('Sign in'), div:has-text('Sign In'), "
            "form:has-text('Email'), input[type='email']"
        )
        if sign_in_prompt and "sign-in" in page.url.lower():
            info("Sign-in wall detected - search may be limited")
            # Try continuing anyway

        # Extract result count
        result_count = 0
        count_el = page.query_selector(".results-context-header__job-count")
        if count_el:
            count_text = count_el.inner_text().strip().replace(",", "")
            count_match = re.search(r"(\d+)", count_text)
            if count_match:
                result_count = int(count_match.group(1))
        info(f"Found {result_count} results")

        # Scroll down to trigger lazy loading
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        page.wait_for_timeout(1000)

        # Extract job cards
        result_list = page.query_selector(".jobs-search__results-list")
        job_cards = []
        if result_list:
            job_cards = result_list.query_selector_all("li")
        else:
            # Fallback: try wider selector
            job_cards = page.query_selector_all(
                ".jobs-search__results-list li, "
                "[class*='search-result']:has(.base-search-card__title), "
                ".job-card-container"
            )

        info(f"Found {len(job_cards)} job cards")

        out = SearchOutput(
            portal=PORTAL,
            query=query,
            filters_requested=filters_req,
            filters_applied={},
            filters_unsupported={},
            pagination={"pages_scanned": 0, "has_more": False},
            warnings=[],
        )

        # Track filters
        applied = {}
        unsupported = {}
        for k, v in filters_req.items():
            if k == "location":
                applied[k] = v
            else:
                unsupported[k] = "LinkedIn search URL does not support this filter via simple URL parameters"

        out.filters_applied = applied
        out.filters_unsupported = unsupported

        for idx, card in enumerate(job_cards):
            if idx >= 20:
                break

            # Job title
            title_el = card.query_selector(".base-search-card__title, [class*='job-title'], h3")
            title = title_el.inner_text().strip() if title_el else None

            # Company
            company_el = card.query_selector(".base-search-card__subtitle, [class*='company-name'], h4")
            company = company_el.inner_text().strip() if company_el else None

            # Location
            location_el = card.query_selector(
                ".job-search-card__location, .base-search-card__metadata, "
                "[class*='location']"
            )
            location = location_el.inner_text().strip() if location_el else None

            # Link
            link_el = card.query_selector("a.base-card__full-link, a[href*='/jobs/view/']")
            if not link_el:
                link_el = title_el if title_el else None

            href = link_el.get_attribute("href") if link_el else None
            # Ensure we get a clean job URL
            job_url = None
            if href:
                if "/jobs/view/" in href:
                    # Extract just the base job URL without tracking params
                    job_id_match = re.search(r"/jobs/view/(\d+)", href)
                    if job_id_match:
                        job_url = f"{SITE}/jobs/view/{job_id_match.group(1)}/"
                    else:
                        job_url = href.split("?")[0] if "?" in href else href
                else:
                    job_url = normalize_url(href, SITE) if href else None

            # Date posted
            date_el = card.query_selector("time")
            date_posted = date_el.get_attribute("datetime") if date_el else None
            if not date_posted and date_el:
                date_posted = date_el.inner_text().strip()

            # Job ID
            job_id = None
            if job_url:
                id_match = re.search(r"/jobs/view/(\d+)", job_url)
                if id_match:
                    job_id = id_match.group(1)

            out.add_result(
                JobResult(
                    title=title,
                    company=company,
                    location=location,
                    date_posted=date_posted,
                    job_url=job_url,
                    source_id=job_id,
                    search_rank=idx + 1,
                )
            )

        # Pagination check
        has_more = result_count > len(out.results) or len(job_cards) >= 20
        next_btn = page.query_selector(
            "button[aria-label='Next'], button:has-text('Next'), "
            "[aria-label='Next page'], .artdeco-pagination__button--next:not([disabled])"
        )
        if next_btn and next_btn.is_enabled():
            has_more = True

        out.pagination = {"pages_scanned": 1, "has_more": has_more}

        # Check for sign-in warning
        sign_in_wall = page.query_selector(
            "div:has-text('Sign in to see'), div:has-text('Create a free account to see')"
        )
        if sign_in_wall:
            out.warnings.append(
                "LinkedIn sign-in wall may be blocking some or all results"
            )

        emit_json(out.to_dict())

    except Exception as exc:
        err(f"Search failed: {exc}")
        sys.exit(1)
    finally:
        if page:
            try:
                page.close()
            except Exception:
                pass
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
