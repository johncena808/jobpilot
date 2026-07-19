"""MyCareersFuture job search — standardised CLI output.

Usage:
    python jobsearch.py --query "software engineer" [--headed|--headless]
    python jobsearch.py --query "data scientist" --filter location=Central --headless
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from playwright.sync_api import Page, sync_playwright

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))  # shared module

from shared import (
    SearchOutput,
    JobResult,
    add_shared_args,
    emit_json,
    err,
    info,
    parse_filters,
    resolve_headless,
)

BASE_URL = "https://www.mycareersfuture.gov.sg/search"
PORTAL = "MyCareersFuture"

# Map standard filter keys to SearchFilters fields.
_FILTER_MAP: dict[str, str] = {
    "minimum_salary": "minimum_salary",
    "employment_type": "employment_types",
    "employment_types": "employment_types",
    "job_function": "job_functions",
    "job_functions": "job_functions",
    "responsive_companies": "responsive_companies",
    "government_support": "government_support",
    "flexible_work_arrangements": "flexible_work_arrangements",
    "job_level": "job_levels",
    "job_levels": "job_levels",
    "location": "locations",
    "locations": "locations",
    "posted_by": "posted_by",
    "sort_by": "sort_by",
}


@dataclass
class SearchFilters:
    minimum_salary: int | None = None
    employment_types: list[str] = field(default_factory=list)
    job_functions: list[str] = field(default_factory=list)
    responsive_companies: bool | None = None
    government_support: list[str] = field(default_factory=list)
    flexible_work_arrangements: list[str] = field(default_factory=list)
    job_levels: list[str] = field(default_factory=list)
    locations: list[str] = field(default_factory=list)
    posted_by: list[str] = field(default_factory=list)
    sort_by: str | None = None


def close_cookie_banner(page: Page) -> None:
    close = page.get_by_role("button", name="Close", exact=True)
    if close.count() and close.first.is_visible():
        close.first.click()


def click_filter_label(page: Page, text: str) -> None:
    label = page.get_by_text(text, exact=True).last
    page.wait_for_timeout(300)
    label.click(force=True)


def choose_select(page: Page, container_id: str, value: str) -> None:
    control = page.locator(f"#{container_id} div[class*='control']").first
    control.click(force=True)
    page.wait_for_timeout(300)
    option = page.locator(f"#{container_id} div[class*='option']").filter(has_text=value).first
    option.click(force=True)


def apply_filters(page: Page, filters: SearchFilters) -> None:
    if filters.minimum_salary is not None:
        page.locator("#min-salary").fill(str(filters.minimum_salary))

    if filters.sort_by:
        choose_select(page, "sort-criteria", filters.sort_by)

    for value in filters.employment_types:
        choose_select(page, "employment-type", value)

    for value in filters.job_functions:
        control = page.locator("#category div[class*='control']").first
        control.scroll_into_view_if_needed()
        control.click(force=True)
        input_box = page.locator("#category input").last
        input_box.fill(value)
        page.wait_for_timeout(800)
        menus = page.locator('div[class*="-menu"]:visible')
        menu = menus.last if menus.count() else page
        option = menu.get_by_text(value, exact=True).last
        if not option.count():
            raise ValueError(f"Job function option not found: {value}")
        option.click(force=True)

    if filters.responsive_companies:
        page.locator("#responsive-employer-switch-toggle").check(force=True)

    for value in filters.government_support:
        click_filter_label(page, value)
    for value in filters.flexible_work_arrangements:
        click_filter_label(page, value)
    for value in filters.job_levels:
        click_filter_label(page, value)
    for value in filters.locations:
        click_filter_label(page, value)
    for value in filters.posted_by:
        click_filter_label(page, value)


def parse_job_card(card: Page) -> dict[str, Any]:
    link = card.locator('[data-testid="job-card-link"]')

    def text(test_id: str) -> str | None:
        node = card.locator(f'[data-testid="{test_id}"]').first
        return node.inner_text().strip() if node.count() else None

    return {
        "url": link.get_attribute("href"),
        "company": text("company-hire-info"),
        "title": text("job-card__job-title"),
        "location": text("job-card__location"),
        "employment_type": text("job-card__employment-type"),
        "seniority": text("job-card__seniority"),
        "job_category": text("job-card__category"),
        "applications": text("job-card__num-of-applications"),
        "posted": text("job-card-date-info"),
        "salary": text("salary-range"),
        "salary_type": text("salary-type"),
        "skills_match": text("skill-matched-desc"),
        "responsive_employer": bool(card.locator('[data-testid="responsive-employer-badge"]').count()),
    }


def search(page: Page, keyword: str | None, filters: SearchFilters) -> dict[str, Any]:
    page.goto(BASE_URL, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(5000)
    close_cookie_banner(page)

    if keyword:
        box = page.locator('input[aria-label="Search"]')
        box.fill(keyword)
    apply_filters(page, filters)

    update = page.get_by_role("button", name="Update Search", exact=True)
    if update.count():
        update.click(force=True)
    else:
        # The responsive layout can omit the filter submit button; the search
        # box remains a reliable submit surface for ordinary keyword searches.
        page.locator('input[aria-label="Search"]').press("Enter")
    page.wait_for_timeout(5000)

    cards = page.locator('[data-testid="job-card"]')
    results = [parse_job_card(cards.nth(i)) for i in range(cards.count())]
    for result in results:
        if result["url"] and result["url"].startswith("/"):
            result["url"] = "https://www.mycareersfuture.gov.sg" + result["url"]

    body = page.locator("body").inner_text()
    count_line = next((line.strip() for line in body.splitlines() if "jobs found" in line), None)
    return {
        "source": PORTAL,
        "captured_at": datetime.now(timezone.utc).isoformat(),
        "query": keyword,
        "filters": asdict(filters),
        "url": page.url,
        "result_count_text": count_line,
        "results": results,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Search MyCareersFuture jobs")
    add_shared_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    headless = resolve_headless(args)
    filters_req = parse_filters(args.filters_arg, args.filters)

    filters_obj = SearchFilters()
    filters_applied: dict[str, str] = {}
    filters_unsupported: dict[str, str] = {}

    for k, v in filters_req.items():
        target = _FILTER_MAP.get(k)
        if target == "minimum_salary":
            try:
                filters_obj.minimum_salary = int(v)
            except ValueError:
                filters_unsupported[k] = f"Invalid numeric value: {v}"
                continue
            filters_applied[k] = v
        elif target in (
            "employment_types", "job_functions", "government_support",
            "flexible_work_arrangements", "job_levels", "locations", "posted_by",
        ):
            getattr(filters_obj, target).append(v)
            filters_applied[k] = v
        elif target == "responsive_companies":
            filters_obj.responsive_companies = v.lower() in ("true", "1", "yes")
            filters_applied[k] = v
        elif target == "sort_by":
            filters_obj.sort_by = v
            filters_applied[k] = v
        else:
            filters_unsupported[k] = "Portal does not expose this filter"

    info(f"Searching MyCareersFuture (headless={headless})")
    if filters_applied:
        info(f"Filters applied: {filters_applied}")
    if filters_unsupported:
        info(f"Filters unsupported: {filters_unsupported}")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        context = browser.new_context(viewport={"width": 1440, "height": 1000})
        try:
            page = context.pages[0] if context.pages else context.new_page()
            payload = search(page, args.query, filters_obj)
            raw_results = payload.get("results", [])

            out = SearchOutput(
                portal=PORTAL,
                query=payload.get("query"),
                filters_requested=filters_req,
                filters_applied=filters_applied,
                filters_unsupported=filters_unsupported,
                pagination={"pages_scanned": 1, "has_more": False},
                warnings=[],
            )
            for idx, card in enumerate(raw_results):
                out.add_result(JobResult(
                    title=card.get("title"),
                    company=card.get("company"),
                    location=card.get("location"),
                    employment_type=card.get("employment_type"),
                    date_posted=card.get("posted"),
                    summary=card.get("salary"),
                    job_url=card.get("url"),
                    source_id=None,
                    search_rank=idx + 1,
                ))

            emit_json(out.to_dict())

        except Exception as exc:
            err(f"Search failed: {exc}")
            sys.exit(1)
        finally:
            context.close()
            browser.close()


if __name__ == "__main__":
    main()
