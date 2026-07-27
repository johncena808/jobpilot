"""Shared helpers for JPMorganChase Careers search and detail extraction."""

from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import quote_plus
import re

from playwright.sync_api import Page, sync_playwright

ROOT = Path(__file__).resolve().parent
DEFAULT_SEARCH_OUTPUT = ROOT / "output" / "search_results.json"
DEFAULT_DETAIL_OUTPUT = ROOT / "output" / "job_details.json"
SITE_ROOT = "https://jpmc.fa.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001"


@dataclass
class SearchFilters:
    location: str | None = None


def build_search_url(keyword: str | None, filters: SearchFilters) -> str:
    parts = []
    if keyword:
        parts.append(f"keyword={quote_plus(keyword)}")
    if filters.location:
        parts.append(f"location={quote_plus(filters.location)}")
    return f"{SITE_ROOT}/jobs" + (f"?{'&'.join(parts)}" if parts else "")


def launch(headed: bool):
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=not headed)
    context = browser.new_context(viewport={"width": 1440, "height": 1600})
    page = context.new_page()
    return playwright, browser, context, page


def wait(page: Page) -> None:
    page.wait_for_load_state("domcontentloaded")
    page.wait_for_timeout(6000)
    try:
        page.wait_for_load_state("networkidle", timeout=8000)
    except Exception:
        pass


def _clean(value: str | None) -> str | None:
    if not value:
        return None
    return re.sub(r"\s+", " ", value).strip() or None


def _section(lines: list[str], heading: str, next_headings: tuple[str, ...]) -> str | None:
    if heading not in lines:
        return None
    start = lines.index(heading) + 1
    end = len(lines)
    for candidate in next_headings:
        if candidate in lines[start:]:
            end = min(end, start + lines[start:].index(candidate))
    return "\n".join(lines[start:end]).strip() or None


def extract_search(page: Page, keyword: str | None, filters: SearchFilters) -> dict[str, Any]:
    anchors = page.locator("a.job-grid-item__link")
    results = []
    seen = set()
    for index in range(anchors.count()):
        anchor = anchors.nth(index)
        href = anchor.get_attribute("href")
        if not href or href in seen:
            continue
        seen.add(href)
        text = anchor.evaluate("(el) => (el.closest('li, .job-grid-item') || el).innerText")
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        results.append(
            {
                "url": href,
                "job_id": (re.search(r"/job/(\\d+)/", href) or [None, None])[1],
                "title": lines[0] if lines else None,
                "location": lines[1] if len(lines) > 1 else None,
                "category": lines[2] if len(lines) > 2 else None,
                "summary": " ".join(lines[3:]) if len(lines) > 3 else None,
                "raw_text": text.strip(),
            }
        )
    body = page.locator("body").inner_text()
    count_match = re.search(r"Job search results\\s+(\\d+)", body, flags=re.I)
    return {
        "source": "JPMorganChase Careers",
        "captured_at": datetime.now(timezone.utc).isoformat(),
        "query": keyword,
        "filters": asdict(filters),
        "url": page.url,
        "result_count_text": count_match.group(0) if count_match else None,
        "result_count": len(results),
        "results": results,
    }


def extract_detail(page: Page) -> dict[str, Any]:
    body = page.locator("body").inner_text()
    lines = [line.strip() for line in body.splitlines() if line.strip()]
    title = page.locator("h1.job-details__title").first.inner_text().strip()
    location = lines[lines.index(title) + 1] if title in lines and lines.index(title) + 1 < len(lines) else None
    job_info = _section(lines, "JOB INFORMATION", ("JOB DESCRIPTION", "ABOUT US", "ABOUT THE TEAM"))
    description = _section(lines, "JOB DESCRIPTION", ("ABOUT US", "ABOUT THE TEAM"))
    about_us = _section(lines, "ABOUT US", ("ABOUT THE TEAM",))
    apply_button = page.locator("button.apply-now-button").first
    return {
        "source": "JPMorganChase Careers",
        "captured_at": datetime.now(timezone.utc).isoformat(),
        "url": page.url,
        "title": title,
        "location": location,
        "job_information": job_info,
        "description": description,
        "about_us": about_us,
        "has_apply_button": apply_button.count() > 0,
        "body_text": _clean(body),
    }
