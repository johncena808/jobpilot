"""Shared helpers for OCBC Careers search and job detail extraction."""

from __future__ import annotations

from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from pathlib import Path
import re
from typing import Any
from urllib.parse import quote_plus, urljoin

from playwright.sync_api import BrowserContext, Page, Playwright, sync_playwright


SITE_ROOT = "https://ocbc.wd102.myworkdayjobs.com"
ENTITY_ID = "6ab8fe885f6e100796eff37a95d20000"
SEARCH_PATH = "/External"
SEARCH_URL = f"{SITE_ROOT}{SEARCH_PATH}?Entity={ENTITY_ID}"

ROOT = Path(__file__).resolve().parent
DEFAULT_SEARCH_OUTPUT = ROOT / "output" / "search_results.json"
DEFAULT_DETAIL_OUTPUT = ROOT / "output" / "job_details.json"
DEFAULT_VIEWPORT = {"width": 1440, "height": 1600}
DEFAULT_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/126.0.0.0 Safari/537.36"
)


@dataclass
class SearchFilters:
    countries: list[str] = field(default_factory=list)
    job_locations: list[str] = field(default_factory=list)
    entities: list[str] = field(default_factory=list)
    organizations: list[str] = field(default_factory=list)
    job_functions: list[str] = field(default_factory=list)
    contract_types: list[str] = field(default_factory=list)
    time_types: list[str] = field(default_factory=list)
    remote_types: list[str] = field(default_factory=list)


def build_search_url(keyword: str | None) -> str:
    if not keyword:
        return SEARCH_URL
    return f"{SEARCH_URL}&q={quote_plus(keyword)}"


def launch_browser(headed: bool) -> tuple[Playwright, BrowserContext, Page]:
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=not headed)
    context = browser.new_context(viewport=DEFAULT_VIEWPORT, user_agent=DEFAULT_USER_AGENT)
    setattr(context, "_owned_browser", browser)
    page = context.pages[0] if context.pages else context.new_page()
    return playwright, context, page


def close_browser(playwright: Playwright, context: BrowserContext) -> None:
    browser = getattr(context, "_owned_browser", None)
    context.close()
    if browser:
        browser.close()
    playwright.stop()


def accept_cookies(page: Page) -> None:
    for name in ("Accept Cookies", "Accept", "I accept"):
        button = page.get_by_role("button", name=name, exact=True)
        if button.count():
            try:
                button.first.click(force=True)
                page.wait_for_timeout(500)
                return
            except Exception:
                continue


def wait_for_results(page: Page) -> None:
    page.wait_for_load_state("domcontentloaded")
    try:
        page.wait_for_load_state("networkidle", timeout=8000)
    except Exception:
        pass
    page.wait_for_timeout(2500)


def _normalize_filter_text(text: str) -> str:
    return re.sub(r"\s*\(\d+\)\s*$", "", text).strip()


def _repair_text(text: str | None) -> str | None:
    if not text:
        return text
    text = (
        text.replace("â€™", "'")
        .replace("â€˜", "'")
        .replace("â€œ", '"')
        .replace("â€\x9d", '"')
        .replace("Â", "")
    )
    if "â" not in text and "�" not in text:
        return text
    try:
        repaired = text.encode("latin1").decode("utf-8")
    except Exception:
        return text
    repaired = (
        repaired.replace("â€™", "'")
        .replace("â€˜", "'")
        .replace("â€œ", '"')
        .replace("â€\x9d", '"')
        .replace("Â", "")
    )
    return repaired


def _find_label(dialog: Page, target: str):
    labels = dialog.locator("label")
    for index in range(labels.count()):
        label = labels.nth(index)
        try:
            text = _normalize_filter_text(label.inner_text())
        except Exception:
            continue
        if text == target:
            return label
    return None


def _click_option(dialog: Page, target: str) -> None:
    label = _find_label(dialog, target)
    if label is None:
        raise ValueError(f"Filter option not found: {target}")
    label.scroll_into_view_if_needed()
    label.click(force=True)


def _open_filter_dialog(page: Page, button_name: str) -> Page:
    button = page.get_by_role("button", name=button_name, exact=True)
    if not button.count():
        raise ValueError(f"Filter button not found: {button_name}")
    button.first.click(force=True)
    page.wait_for_timeout(700)
    dialog = page.locator('[role="dialog"]').first
    if not dialog.count():
        raise RuntimeError(f"Filter dialog did not open for {button_name}")
    return dialog


def _apply_basic_filter(page: Page, button_name: str, values: list[str]) -> None:
    if not values:
        return
    dialog = _open_filter_dialog(page, button_name)
    clear = dialog.get_by_role("button", name="Clear", exact=True)
    if clear.count():
        clear.first.click(force=True)
        page.wait_for_timeout(250)
    for value in values:
        _click_option(dialog, value)
        page.wait_for_timeout(120)
    view_jobs = dialog.get_by_role("button", name="View Jobs", exact=True)
    if view_jobs.count():
        view_jobs.first.click(force=True)
        page.wait_for_timeout(1200)


def _expand_more_panel(dialog: Page, panel_name: str) -> None:
    button = dialog.locator(f'button[data-automation-id="{panel_name}-expand"]')
    if not button.count():
        raise ValueError(f"More-panel button not found: {panel_name}")
    button.first.click(force=True)
    dialog.page.wait_for_timeout(700)


def apply_filters(page: Page, filters: SearchFilters) -> None:
    _apply_basic_filter(page, "Country", filters.countries)
    _apply_basic_filter(page, "Job Location", filters.job_locations)
    _apply_basic_filter(page, "Entity", filters.entities)

    if any([filters.organizations, filters.job_functions, filters.contract_types, filters.time_types, filters.remote_types]):
        dialog = _open_filter_dialog(page, "More")
        if filters.organizations:
            _expand_more_panel(dialog, "Organization")
            for value in filters.organizations:
                _click_option(dialog, value)
                page.wait_for_timeout(120)
        if filters.job_functions:
            _expand_more_panel(dialog, "Job Function")
            for value in filters.job_functions:
                _click_option(dialog, value)
                page.wait_for_timeout(120)
        if filters.contract_types:
            _expand_more_panel(dialog, "Contract Type")
            for value in filters.contract_types:
                _click_option(dialog, value)
                page.wait_for_timeout(120)
        if filters.time_types:
            _expand_more_panel(dialog, "Time Type")
            for value in filters.time_types:
                _click_option(dialog, value)
                page.wait_for_timeout(120)
        if filters.remote_types:
            _expand_more_panel(dialog, "Remote Type")
            for value in filters.remote_types:
                _click_option(dialog, value)
                page.wait_for_timeout(120)
        view_jobs = dialog.get_by_role("button", name="View Jobs", exact=True)
        if view_jobs.count():
            view_jobs.first.click(force=True)
            page.wait_for_timeout(1200)


def _text_by_automation_id(scope: Page, automation_id: str) -> str | None:
    node = scope.locator(f'[data-automation-id="{automation_id}"]').first
    if not node.count():
        return None
    try:
        text = node.inner_text().strip()
    except Exception:
        return None
    return text or None


def _field_block_value(scope: Page, automation_id: str) -> str | None:
    text = _text_by_automation_id(scope, automation_id)
    if not text:
        return None
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if len(lines) >= 2:
        return _repair_text(" ".join(lines[1:]).strip() or None)
    return _repair_text(lines[0] if lines else None)


def parse_search_results(page: Page, keyword: str | None, filters: SearchFilters) -> dict[str, Any]:
    cards = page.locator('section[data-automation-id="jobResults"] li')
    results: list[dict[str, Any]] = []
    for index in range(cards.count()):
        card = cards.nth(index)
        title_link = card.locator('a[data-automation-id="jobTitle"]').first
        if not title_link.count():
            continue
        href = title_link.get_attribute("href") or ""
        if href:
            href = urljoin(SITE_ROOT, href)
        subtitle = _text_by_automation_id(card, "subtitle") or ""
        requisition_id = None
        company = None
        match = re.match(r"^(JR\d+)(.*)$", subtitle.strip())
        if match:
            requisition_id = match.group(1)
            company = match.group(2).strip() or None
        else:
            company = subtitle.strip() or None
        results.append(
            {
                "url": href or None,
                "title": _repair_text(title_link.inner_text().strip() or None),
                "locations": _field_block_value(card, "locations"),
                "posted_on": _field_block_value(card, "postedOn"),
                "requisition_id": requisition_id,
                "company": _repair_text(company),
                "raw_text": _repair_text(card.inner_text().strip()),
            }
        )

    count_text = None
    body_text = page.locator("body").inner_text()
    for line in body_text.splitlines():
        line = line.strip()
        if "jobs found" in line.lower() or re.match(r"\d+\s*-\s*\d+\s+of\s+\d+\s+jobs", line.lower()):
            count_text = line
            break

    return {
        "source": "OCBC Careers",
        "captured_at": datetime.now(timezone.utc).isoformat(),
        "query": keyword,
        "filters": asdict(filters),
        "url": page.url,
        "result_count_text": count_text,
        "result_count": len(results),
        "results": results,
    }


def extract_detail(page: Page) -> dict[str, Any]:
    title = _text_by_automation_id(page, "jobPostingHeader") or page.title()
    body_text = _text_by_automation_id(page, "jobPostingDescription") or page.locator("body").inner_text()
    apply_link = page.locator('a[data-automation-id="adventureButton"]').first
    apply_url = apply_link.get_attribute("href") if apply_link.count() else None
    if apply_url:
        apply_url = urljoin(page.url, apply_url)

    sections = {
        "who_we_are": None,
        "what_you_do": None,
        "who_you_are": None,
        "what_we_offer": None,
    }
    text = body_text
    patterns = {
        "who_we_are": r"WHO WE ARE:(.*?)(?:What You Do|What We Do|Who You Are|What we offer:|What We Offer|$)",
        "what_you_do": r"What You Do(.*?)(?:Who You Are|What we offer:|What We Offer|$)",
        "who_you_are": r"Who You Are(.*?)(?:What we offer:|What We Offer|$)",
        "what_we_offer": r"What we offer:(.*)$",
    }
    for key, pattern in patterns.items():
        match = re.search(pattern, text, flags=re.S | re.I)
        if match:
            sections[key] = re.sub(r"\s+", " ", match.group(1)).strip() or None

    return {
        "source": "OCBC Careers",
        "captured_at": datetime.now(timezone.utc).isoformat(),
        "url": page.url,
        "title": _repair_text(title),
        "remote_type": _field_block_value(page, "remoteType"),
        "locations": _field_block_value(page, "locations"),
        "time_type": _field_block_value(page, "time"),
        "posted_on": _field_block_value(page, "postedOn"),
        "job_requisition_id": _field_block_value(page, "requisitionId"),
        "apply_url": apply_url,
        "description": _repair_text(body_text.strip() or None),
        "sections": sections,
        "page_text": _repair_text(page.locator("body").inner_text()),
    }
