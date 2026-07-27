"""Shared helpers for Careers@Gov search and detail extraction."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from urllib.parse import quote_plus, urljoin
import re

from playwright.sync_api import Browser, BrowserContext, Locator, Page, Playwright, sync_playwright


SITE_ROOT = "https://jobs.careers.gov.sg"
SEARCH_URL = f"{SITE_ROOT}/"
ROOT = Path(__file__).resolve().parent
DEFAULT_SEARCH_OUTPUT = ROOT / "output" / "search_results.json"
DEFAULT_DETAIL_OUTPUT = ROOT / "output" / "job_details.json"
DEFAULT_VIEWPORT = {"width": 1440, "height": 1000}
DEFAULT_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/126.0.0.0 Safari/537.36"
)


@dataclass
class SearchFilters:
    employment_types: list[str] = field(default_factory=list)
    relevant_experience_required: list[str] = field(default_factory=list)
    organisations: list[str] = field(default_factory=list)
    job_functions: list[str] = field(default_factory=list)
    sort_by: str | None = None


def build_search_url(keyword: str | None) -> str:
    if not keyword:
        return SEARCH_URL
    return f"{SEARCH_URL}?q={quote_plus(keyword)}"


def launch_browser(headed: bool) -> tuple[Playwright, Browser, BrowserContext, Page]:
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=not headed)
    context = browser.new_context(viewport=DEFAULT_VIEWPORT, user_agent=DEFAULT_USER_AGENT)
    page = context.new_page()
    return playwright, browser, context, page


def wait_for_results(page: Page) -> None:
    page.wait_for_load_state("domcontentloaded")
    page.wait_for_timeout(5000)


def open_filters(page: Page) -> None:
    page.get_by_role("button", name="Filters").click(force=True)
    page.wait_for_timeout(800)


def _click_exact_text_within(locator: Locator, text: str) -> None:
    locator.evaluate(
        """
        (root, targetText) => {
          const isVisible = (el) => {
            const rect = el.getBoundingClientRect();
            const style = window.getComputedStyle(el);
            return rect.width > 0 && rect.height > 0 && style.display !== 'none' && style.visibility !== 'hidden';
          };
          const candidates = Array.from(root.querySelectorAll('button, label, div, span, a, li'))
            .filter((el) => isVisible(el) && (el.innerText || '').trim() === targetText);
          if (!candidates.length) {
            throw new Error(`Could not find exact text: ${targetText}`);
          }
          candidates[0].click();
        }
        """,
        text,
    )


def select_filter_tab(page: Page, tab_name: str) -> None:
    page.get_by_role("button", name=tab_name, exact=True).click(force=True)
    page.wait_for_timeout(300)


def select_filter_value(page: Page, value: str) -> None:
    _click_exact_text_within(page.locator("body"), value)


def apply_filters(page: Page, filters: SearchFilters) -> None:
    if not any([filters.employment_types, filters.relevant_experience_required, filters.organisations, filters.job_functions, filters.sort_by]):
        return

    open_filters(page)

    if filters.sort_by:
        page.get_by_role("button", name="Sort by latest").click(force=True)
        page.wait_for_timeout(300)
        _click_exact_text_within(page.locator("body"), filters.sort_by)

    if filters.employment_types:
        for value in filters.employment_types:
            page.get_by_text(value, exact=True).first.click(force=True)

    if filters.relevant_experience_required:
        select_filter_tab(page, "Relevant experience required")
        for value in filters.relevant_experience_required:
            page.get_by_text(value, exact=True).first.click(force=True)

    if filters.organisations:
        select_filter_tab(page, "Organisations")
        for value in filters.organisations:
            checkbox = page.get_by_role("checkbox", name=value)
            if checkbox.count():
                checkbox.first.check(force=True)
            else:
                page.get_by_text(value, exact=True).first.click(force=True)

    if filters.job_functions:
        select_filter_tab(page, "Job function")
        for value in filters.job_functions:
            checkbox = page.get_by_role("checkbox", name=value)
            if checkbox.count():
                checkbox.first.check(force=True)
            else:
                page.get_by_text(value, exact=True).first.click(force=True)

    page.get_by_role("button", name="Show results").click(force=True)
    page.wait_for_timeout(2500)


def parse_search_card(anchor: Locator) -> dict[str, Any]:
    text = anchor.inner_text().strip()
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    title = lines[0] if lines else None
    agency = None
    category = None
    employment_type = None
    closing_date = None
    is_new = False

    if len(lines) > 1 and lines[1].lower() == "new":
        is_new = True
    if len(lines) > 2:
        agency_category = lines[2]
        if " | " in agency_category:
            agency, category = agency_category.split(" | ", 1)
        else:
            agency = agency_category
    if len(lines) > 3:
        employment_type = lines[3]
    if len(lines) > 4:
        closing_date = lines[4]

    href = anchor.get_attribute("href")
    if href:
        href = urljoin(SITE_ROOT, href)

    return {
        "url": href,
        "title": title,
        "agency": agency,
        "category": category,
        "employment_type": employment_type,
        "closing_date": closing_date,
        "is_new": is_new,
        "raw_text": text,
    }


def extract_search_payload(page: Page, keyword: str | None, filters: SearchFilters) -> dict[str, Any]:
    cards = page.locator("a.chakra-linkbox__overlay")
    results = [parse_search_card(cards.nth(i)) for i in range(cards.count())]
    body = page.locator("body").inner_text()
    result_count_line = next((line.strip() for line in body.splitlines() if "results" in line.lower()), None)
    return {
        "source": "Careers@Gov",
        "captured_at": None,
        "query": keyword,
        "filters": filters.__dict__,
        "url": page.url,
        "result_count_text": result_count_line,
        "results": results,
    }


import re

def _norm_line(line: str) -> str:
    """Normalize a body line by stripping square brackets."""
    return re.sub(r'^\[([^\]]+)\]$', r'\1', line)

def _section_between(lines: list[str], heading: str, next_heading: str | None = None) -> str | list[str] | None:
    """Extract content lines between *heading* and *next_heading*.

    Handles both plain headings and [bracket] formats.
    """
    norm_lines = [_norm_line(l) for l in lines]
    try:
        start = norm_lines.index(heading) + 1
    except ValueError:
        return None
    end = len(lines)
    if next_heading:
        try:
            end = norm_lines.index(next_heading, start)
        except ValueError:
            pass
    chunk = [lines[i] for i in range(start, end) if lines[i]]
    return chunk


def _find_value_after(lines: list[str], key: str) -> str | None:
    """Return the non-empty line immediately after a line containing *key*."""
    for i, line in enumerate(lines):
        if key.lower() in line.lower() and i + 1 < len(lines):
            val = lines[i + 1]
            if val and not val.startswith("[") and not val.startswith("http"):
                return val
    return None

def _find_closing_date(lines: list[str]) -> str | None:
    for line in lines:
        m = re.search(r'closing on\s+(\d{1,2}\s+\w+\s+\d{4})', line, re.IGNORECASE)
        if m:
            return f"Closing on {m.group(1)}"
    return None

def _find_employment_type(lines: list[str]) -> str | None:
    for line in lines:
        if any(t in line for t in ["Permanent", "Contract", "Fixed Terms", "Full-Time", "Part-Time", "Temporary"]):
            return line
    return None

def _find_organisation(lines: list[str], exclude: set | None = None) -> str | None:
    """Find the first all-caps organisation line that isn't a section heading."""
    skip = exclude or set()
    for line in lines:
        clean = line.strip()
        if not clean or clean in skip:
            continue
        if clean.isupper() and len(clean) > 5:
            return clean
    return None

def parse_detail_payload(page: Page) -> dict[str, Any]:
    body = page.locator("body").inner_text()
    raw_lines = [line.strip() for line in body.splitlines() if line.strip()]
    title = page.locator("h1").first.inner_text().strip()

    # Find organisation: usually the all-caps line near the title
    organisation = None
    try:
        ti = raw_lines.index(title) if title in raw_lines else -1
        if ti > 0:
            candidate = raw_lines[ti - 1]
            if candidate.isupper() and len(candidate) > 5:
                organisation = candidate
    except ValueError:
        pass
    if not organisation:
        organisation = _find_organisation(raw_lines, exclude={"APPLY", "SAVE", "EASY APPLY"})

    employment_type = _find_employment_type(raw_lines)
    closing_date = _find_closing_date(raw_lines)

    role_summary = _section_between(raw_lines, "What the role is", "What you will be working on")
    responsibilities = _section_between(raw_lines, "What you will be working on", "What we are looking for")
    requirements = _section_between(raw_lines, "What we are looking for", "About your application process")
    application_process = _section_between(raw_lines, "About your application process", "About")
    org_heading = f"About {organisation}" if organisation else "About"
    about_organisation = _section_between(raw_lines, org_heading, "Careers@Gov Singapore")

    apply_url = None
    apply_button = page.get_by_role("button", name="Apply")
    if apply_button.count():
        apply_url = page.url

    return {
        "source": "Careers@Gov",
        "captured_at": None,
        "url": page.url,
        "title": title,
        "organisation": organisation,
        "employment_type": employment_type,
        "closing_date": closing_date,
        "role_summary": role_summary,
        "responsibilities": responsibilities,
        "requirements": requirements,
        "application_process": application_process,
        "about_organisation": about_organisation,
        "apply_url": apply_url,
        "body_text": body,
    }
