"""Shared helpers for Indeed Singapore search and detail capture."""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, quote_plus, urlencode, urlparse

from playwright.sync_api import Page


ROOT = Path(__file__).resolve().parent
BASE_URL = "https://sg.indeed.com/jobs"
DETAIL_URL_TEMPLATE = "https://sg.indeed.com/viewjob?jk={jk}&from=serp&vjs=3"
DEFAULT_LOCATION = "Singapore"
DEFAULT_QUERY = "forward deployed engineer"
DEFAULT_VIEWPORT = {"width": 1440, "height": 1000}
CONTEXT_OPTIONS = {
    "viewport": DEFAULT_VIEWPORT,
    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36",
    "locale": "en-SG",
    "timezone_id": "Asia/Singapore",
    "color_scheme": "light",
}

FILTER_LABELS = ("Pay", "Remote", "Job type", "Job Language", "Date posted")
NAVISH = re.compile(
    r"^(skip to main content|messages unread count \d+|start of main content|home|jobs|companies|salaries|sign in|sign up|upload your cv|apply|save|report job|view similar jobs with this employer|return to search result|get email updates|privacy|terms|cookie|accept all cookies|reject all|cookies settings)$",
    re.I,
)


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def build_search_url(query: str, location: str = DEFAULT_LOCATION) -> str:
    params = urlencode({"q": query, "l": location}, quote_via=quote_plus)
    return f"{BASE_URL}?{params}"


def build_detail_url(job_id: str) -> str:
    return DETAIL_URL_TEMPLATE.format(jk=job_id)


def launch_options(headless: bool) -> dict[str, Any]:
    return {
        "headless": headless,
        "args": ["--disable-blink-features=AutomationControlled"],
    }


def launch_browser(playwright, headless: bool):
    options = launch_options(headless)
    try:
        return playwright.chromium.launch(channel="chrome", **options)
    except Exception:
        return playwright.chromium.launch(**options)


def create_context(browser):
    context = browser.new_context(**CONTEXT_OPTIONS)
    context.add_init_script(
        "Object.defineProperty(navigator, 'webdriver', {get: () => undefined});"
    )
    return context


def page_title(page: Page) -> str:
    try:
        return page.title()
    except Exception:
        return ""


def wait_ready(page: Page) -> None:
    page.wait_for_timeout(2000)
    try:
        page.wait_for_load_state("networkidle", timeout=10000)
    except Exception:
        pass


def accept_cookie_banner(page: Page) -> None:
    candidates = [
        r"Accept all",
        r"Accept All",
        r"I agree",
        r"Accept Cookies",
        r"Accept all cookies",
    ]
    for pattern in candidates:
        try:
            button = page.get_by_role("button", name=re.compile(pattern, re.I)).first
            if button.count() and button.is_visible():
                button.click(force=True)
                page.wait_for_timeout(1000)
                return
        except Exception:
            continue
    try:
        text_button = page.get_by_text(re.compile(r"Accept all|Accept All|I agree", re.I)).first
        if text_button.count() and text_button.is_visible():
            text_button.click(force=True)
            page.wait_for_timeout(1000)
    except Exception:
        pass


def clean_text(value: str | None) -> str:
    return re.sub(r"\s+", " ", (value or "")).strip()


def visible_filter_labels(page: Page) -> list[str]:
    try:
        items = page.locator("button, [role='button'], a")
        labels: list[str] = []
        for idx in range(min(items.count(), 120)):
            try:
                node = items.nth(idx)
                if not node.is_visible():
                    continue
                text = clean_text(node.inner_text())
                if text in FILTER_LABELS and text not in labels:
                    labels.append(text)
            except Exception:
                continue
        return labels
    except Exception:
        return []


def _normalize_title(text: str, aria: str | None) -> str:
    title = clean_text(aria or text)
    title = re.sub(r"^full details of\s+", "", title, flags=re.I)
    title = re.sub(r"^job details for\s+", "", title, flags=re.I)
    return title.strip()


def extract_search_results(page: Page, query: str, location: str = DEFAULT_LOCATION, limit: int = 25) -> dict[str, Any]:
    links = page.locator("a[href]")
    results: list[dict[str, Any]] = []
    seen: set[str] = set()

    for idx in range(links.count()):
        if len(results) >= limit:
            break
        try:
            node = links.nth(idx)
            if not node.is_visible():
                continue
            href = node.get_attribute("href") or ""
            aria = node.get_attribute("aria-label")
            text = clean_text(node.inner_text())
            if not href:
                continue
            href_lower = href.lower()
            aria_lower = (aria or "").lower()
            text_lower = text.lower()
            if not (
                "/rc/clk?" in href_lower
                or "/viewjob?" in href_lower
                or "full details of" in aria_lower
                or "full details of" in text_lower
                or "job post" in text_lower
            ):
                continue
            job_id = ""
            if "jk=" in href_lower:
                parsed = parse_qs(urlparse(href).query)
                job_id = parsed.get("jk", [""])[0]
            title = _normalize_title(text, aria)
            key = job_id or href
            if key in seen:
                continue
            seen.add(key)
            results.append(
                {
                    "title": title or text,
                    "url": href,
                    "job_id": job_id,
                    "aria_label": aria or "",
                }
            )
        except Exception:
            continue

    body_text = ""
    try:
        body_text = clean_text(page.locator("body").inner_text())
    except Exception:
        pass

    return {
        "source": "Indeed Singapore",
        "captured_at": utc_now(),
        "query": query,
        "location": location,
        "url": page.url,
        "title": page_title(page),
        "filters": visible_filter_labels(page),
        "result_count": len(results),
        "results": results,
        "body_excerpt": body_text[:1500],
    }


def extract_job_detail(page: Page) -> dict[str, Any]:
    body_text = ""
    try:
        body_text = page.locator("body").inner_text()
    except Exception:
        body_text = ""
    normalized = clean_text(body_text)

    h1 = ""
    try:
        node = page.locator("h1").first
        if node.count():
            h1 = clean_text(node.inner_text())
    except Exception:
        pass

    buttons: list[str] = []
    try:
        nodes = page.locator("button, [role='button'], a")
        for idx in range(min(nodes.count(), 140)):
            try:
                node = nodes.nth(idx)
                if not node.is_visible():
                    continue
                text = clean_text(node.inner_text())
                if text and re.search(r"Apply|Report job|Save|Company site|Return to Search Result", text, re.I):
                    if text not in buttons:
                        buttons.append(text)
            except Exception:
                continue
    except Exception:
        pass

    lines = [clean_text(line) for line in body_text.splitlines() if clean_text(line)]
    top_lines = lines[:20]

    return {
        "source": "Indeed Singapore",
        "captured_at": utc_now(),
        "url": page.url,
        "title": page_title(page),
        "h1": h1,
        "has_job_details_section": "Job details" in body_text,
        "has_apply_on_company_site": "Apply on company site" in body_text,
        "has_report_job": "Report job" in body_text,
        "buttons": buttons,
        "top_lines": top_lines,
        "body_excerpt": normalized[:4000],
    }
