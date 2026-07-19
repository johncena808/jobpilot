"""Shared helpers for Tech in Asia Jobs search and detail extraction."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from urllib.parse import quote_plus, urljoin
import re

from playwright.sync_api import Browser, BrowserContext, Locator, Page, Playwright, sync_playwright


SITE_ROOT = "https://www.techinasia.com"
SEARCH_URL = f"{SITE_ROOT}/jobs/search"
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
    locations: list[str] = field(default_factory=list)
    years_of_experience: list[str] = field(default_factory=list)
    job_types: list[str] = field(default_factory=list)
    job_functions: list[str] = field(default_factory=list)
    minimum_salary: int | None = None
    has_equity: bool = False
    skills: list[str] = field(default_factory=list)
    industries: list[str] = field(default_factory=list)
    company_sizes: list[str] = field(default_factory=list)
    exclude_keywords: list[str] = field(default_factory=list)


def build_search_url(keyword: str | None) -> str:
    if not keyword:
        return SEARCH_URL
    return f"{SEARCH_URL}?query={quote_plus(keyword)}"


def launch_browser(headed: bool) -> tuple[Playwright, Browser, BrowserContext, Page]:
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=not headed)
    context = browser.new_context(viewport=DEFAULT_VIEWPORT, user_agent=DEFAULT_USER_AGENT)
    page = context.new_page()
    return playwright, browser, context, page


def wait_for_results(page: Page) -> None:
    page.wait_for_load_state("domcontentloaded")
    page.wait_for_timeout(5500)


def _is_visible_element(page: Page, locator: Locator) -> bool:
    return locator.count() > 0 and locator.first.is_visible()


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


def _click_first_visible_text(page: Page, text: str) -> None:
    locator = page.get_by_text(text, exact=True)
    if locator.count() == 0:
        raise ValueError(f"Text not found: {text}")
    locator.first.click(force=True)


def open_location_dropdown(page: Page) -> Locator:
    page.get_by_role("button", name="Location").click(force=True)
    page.wait_for_timeout(500)
    return page.locator("div.dropdown-content")


def open_filter_modal(page: Page) -> Locator:
    page.get_by_role("button", name="Filter").click(force=True)
    page.wait_for_timeout(500)
    return page.locator("div.advanced-filter-modal")


def select_location(page: Page, location: str) -> None:
    dropdown = open_location_dropdown(page)
    _click_exact_text_within(dropdown, location)


def select_filter_tab(modal: Locator, tab_name: str) -> None:
    modal.get_by_text(tab_name, exact=True).first.click(force=True)


def select_filter_value(modal: Locator, value: str) -> None:
    _click_exact_text_within(modal, value)


def fill_visible_input(modal: Locator, value: str, *, placeholder: str | None = None) -> None:
    if placeholder:
        input_box = modal.locator(f'input[placeholder="{placeholder}"]').filter(has_text="").first
        if input_box.count():
            input_box.fill(value)
            return
    inputs = modal.locator('input[type="text"]')
    for index in range(inputs.count()):
        input_box = inputs.nth(index)
        if input_box.is_visible():
            input_box.fill(value)
            return
    raise ValueError(f"Could not find a visible text input for value: {value}")


def apply_location_filters(page: Page, locations: list[str]) -> None:
    if not locations:
        return
    dropdown = open_location_dropdown(page)
    for location in locations:
        _click_exact_text_within(dropdown, location)
    page.get_by_role("button", name="APPLY").first.click(force=True)
    page.wait_for_timeout(300)


def apply_modal_filters(page: Page, filters: SearchFilters) -> None:
    if not any(
        [
            filters.years_of_experience,
            filters.job_types,
            filters.job_functions,
            filters.minimum_salary is not None,
            filters.has_equity,
            filters.skills,
            filters.industries,
            filters.company_sizes,
            filters.exclude_keywords,
        ]
    ):
        return

    modal = open_filter_modal(page)

    if filters.years_of_experience:
        select_filter_tab(modal, "Years of experience")
        for value in filters.years_of_experience:
            select_filter_value(modal, value)

    if filters.job_types:
        select_filter_tab(modal, "Job type")
        for value in filters.job_types:
            select_filter_value(modal, value)

    if filters.job_functions:
        select_filter_tab(modal, "Job Function")
        for value in filters.job_functions:
            select_filter_value(modal, value)

    if filters.minimum_salary is not None or filters.has_equity:
        select_filter_tab(modal, "Salary")
        if filters.minimum_salary is not None:
            salary_input = modal.locator('input[placeholder="Input minimum salary"]').first
            salary_input.fill(str(filters.minimum_salary))
            apply_salary = modal.get_by_role("button", name="APPLY")
            if apply_salary.count():
                apply_salary.first.click(force=True)
                page.wait_for_timeout(300)
        if filters.has_equity:
            equity_checkbox = modal.locator('input[type="checkbox"]').first
            equity_checkbox.check(force=True)

    if filters.skills:
        select_filter_tab(modal, "Skills")
        for value in filters.skills:
            select_filter_value(modal, value)

    if filters.industries:
        select_filter_tab(modal, "Industry")
        for value in filters.industries:
            select_filter_value(modal, value)

    if filters.company_sizes:
        select_filter_tab(modal, "Company size")
        for value in filters.company_sizes:
            select_filter_value(modal, value)

    if filters.exclude_keywords:
        select_filter_tab(modal, "Exclude")
        for keyword in filters.exclude_keywords:
            inputs = modal.locator('input[type="text"]').filter(has_text="").all()
            input_box = next((item for item in inputs if item.is_visible()), None)
            if input_box is None:
                raise ValueError("Exclude keyword input not found")
            input_box.fill(keyword)
            add_button = modal.get_by_role("button", name="ADD")
            if add_button.count():
                add_button.first.click(force=True)
                page.wait_for_timeout(200)

    modal.get_by_role("button", name="APPLY FILTERS").first.click(force=True)
    page.wait_for_timeout(2500)


def parse_search_card(card: Locator) -> dict[str, Any]:
    def text(selector: str) -> str | None:
        node = card.locator(selector).first
        return node.inner_text().strip() if node.count() else None

    href = card.locator("h3.job-title a").first.get_attribute("href")
    if href:
        href = urljoin(SITE_ROOT, href)

    return {
        "url": href,
        "title": text("h3.job-title a"),
        "company": text("div.company-name a"),
        "industry": text("span.industry"),
        "posted": text("time.job-posted-time"),
        "location": text("div.job-details-item .label"),
        "work_mode": text("div.badge.work-type-badge span"),
        "employment_type": card.locator("div.job-details-item .label").nth(1).inner_text().strip()
        if card.locator("div.job-details-item .label").count() > 1
        else None,
        "experience": text("div.job-footer .badge.primary span"),
        "skills_summary": text("span.job-skills"),
        "function_badge": text("div.job-badges .badge span"),
        "raw_text": card.inner_text().strip(),
    }


def extract_search_payload(page: Page, keyword: str | None, filters: SearchFilters) -> dict[str, Any]:
    cards = page.locator("div.search-result-list div.job-item")
    results = [parse_search_card(cards.nth(i)) for i in range(cards.count())]
    body = page.locator("body").inner_text()
    result_count_line = next((line.strip() for line in body.splitlines() if line.strip().startswith("Showing ")), None)
    return {
        "source": "Tech in Asia Jobs",
        "captured_at": None,
        "query": keyword,
        "filters": filters.__dict__,
        "url": page.url,
        "result_count_text": result_count_line,
        "results": results,
    }


def extract_job_description_text(page: Page) -> str | None:
    section = page.locator("section").filter(
        has=page.get_by_role("heading", name="Job description & requirements")
    ).first
    return section.inner_text().strip() if section.count() else None


def extract_required_skills(page: Page) -> list[str]:
    section = page.locator("section").filter(has=page.get_by_role("heading", name="Required skills")).first
    if not section.count():
        return []
    tags = section.locator("[data-cy='tag']")
    return [tags.nth(i).inner_text().strip() for i in range(tags.count()) if tags.nth(i).inner_text().strip()]


def parse_detail_summary_lines(body_text: str, title: str) -> dict[str, str | None]:
    lines = [line.strip() for line in body_text.splitlines() if line.strip()]
    summary: dict[str, str | None] = {
        "company": None,
        "location": None,
        "salary": None,
        "date_created": None,
        "last_updated": None,
        "function": None,
        "employment_type": None,
        "experience": None,
        "vacancies": None,
    }

    if title in lines:
        title_index = lines.index(title)
        if title_index + 1 < len(lines):
            summary["company"] = lines[title_index + 1]
        if title_index + 2 < len(lines):
            summary["location"] = lines[title_index + 2]
        salary_index = title_index + 3
        if salary_index < len(lines) and not lines[salary_index].startswith("Date created:") and "Last updated:" not in lines[salary_index]:
            summary["salary"] = lines[salary_index]
            salary_index += 1
        if salary_index < len(lines):
            date_line = lines[salary_index]
            created_match = re.search(r"Date created:\s*(.+?)Last updated:\s*(.+)", date_line)
            if created_match:
                summary["date_created"] = created_match.group(1).strip()
                summary["last_updated"] = created_match.group(2).strip()
        meta_index = salary_index + 1
        if meta_index < len(lines):
            meta_line = lines[meta_index]
            function_match = re.search(
                r"Function:\s*(.+?)Type:\s*(.+?)Experience:\s*(.+?)Vacancies:\s*(.+)", meta_line
            )
            if function_match:
                summary["function"] = function_match.group(1).strip()
                summary["employment_type"] = function_match.group(2).strip()
                summary["experience"] = function_match.group(3).strip()
                summary["vacancies"] = function_match.group(4).strip()

    return summary
