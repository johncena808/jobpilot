"""Shared helpers for standardized job portal adapters."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Any, TextIO

from playwright.sync_api import Page, sync_playwright


# ---------------------------------------------------------------------------
# Standard CLI argument parsing
# ---------------------------------------------------------------------------

def add_shared_args(parser: argparse.ArgumentParser, default_portal: str = "") -> None:
    """Add the standard shared CLI arguments to *parser*."""
    parser.add_argument("--query", default=None, help="Search query (keyword)")
    parser.add_argument(
        "--filter",
        dest="filters_arg",
        action="append",
        default=[],
        help="Key=value filter (repeatable)",
    )
    parser.add_argument(
        "--filters",
        type=Path,
        default=None,
        help="JSON file containing filter key-value pairs",
    )
    parser.add_argument("--max-pages", type=int, default=3, help="Maximum result pages to scan")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--headed", action="store_true", default=None, help="Show browser")
    group.add_argument("--headless", action="store_true", default=None, help="Hide browser (default)")
    if default_portal:
        parser.set_defaults(portal=default_portal)


def add_detail_args(parser: argparse.ArgumentParser, default_portal: str = "") -> None:
    """Add standard job-detail CLI arguments to *parser*."""
    parser.add_argument("--url", required=True, help="Job posting URL")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--headed", action="store_true", default=None, help="Show browser")
    group.add_argument("--headless", action="store_true", default=None, help="Hide browser (default)")
    if default_portal:
        parser.set_defaults(portal=default_portal)


def resolve_headless(args: argparse.Namespace) -> bool:
    """Return True for headless mode given parsed args."""
    if args.headed:
        return False
    return True


def parse_filters(
    filters_arg: list[str] | None,
    filters_file: Path | None,
) -> dict[str, str]:
    """Parse --filter key=value pairs and/or --filters JSON file into a dict."""
    result: dict[str, str] = {}
    if filters_arg:
        for kv in filters_arg:
            if "=" in kv:
                k, v = kv.split("=", 1)
                result[k.strip()] = v.strip()
            else:
                result[kv.strip()] = ""
    if filters_file:
        try:
            data = json.loads(filters_file.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                result.update({str(k): str(v) for k, v in data.items()})
        except (json.JSONDecodeError, OSError) as exc:
            print(json.dumps({"error": f"Cannot read filters file: {exc}"}), file=sys.stderr)
    return result


# ---------------------------------------------------------------------------
# Playwright lifecycle helpers
# ---------------------------------------------------------------------------

DEFAULT_VIEWPORT = {"width": 1440, "height": 900}
DEFAULT_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/125.0.0.0 Safari/537.36"
)


def launch_browser(headless: bool = True) -> tuple[Any, Any, Any, Page]:
    """Start Playwright with realistic fingerprint and return (playwright, browser, context, page)."""
    p = sync_playwright().start()
    browser = p.chromium.launch(
        headless=headless,
        args=[
            "--no-sandbox",
            "--disable-blink-features=AutomationControlled",
            "--disable-features=IsolateOrigins,site-per-process",
        ],
    )
    context = browser.new_context(
        viewport=DEFAULT_VIEWPORT,
        user_agent=DEFAULT_USER_AGENT,
        locale="en-SG",
        timezone_id="Asia/Singapore",
        geolocation={"latitude": 1.3521, "longitude": 103.8198},
        permissions=["geolocation"],
    )
    page = context.new_page()
    # Remove webdriver property
    page.evaluate("() => { Object.defineProperty(navigator, 'webdriver', { get: () => undefined }) }")
    return p, browser, context, page


def close_browser(playwright: Any, browser: Any, context: Any) -> None:
    """Safely close Playwright resources."""
    try:
        context.close()
    except Exception:
        pass
    try:
        browser.close()
    except Exception:
        pass
    try:
        playwright.stop()
    except Exception:
        pass


# ---------------------------------------------------------------------------
# Standard output helpers
# ---------------------------------------------------------------------------

def emit_json(obj: Any, file: TextIO = sys.stdout) -> None:
    """Write *obj* as JSON to *file* (default stdout)."""
    json.dump(obj, file, indent=2, default=str, ensure_ascii=False)
    file.write("\n")


def warn(msg: str) -> None:
    """Write a warning message to stderr."""
    print(f"[WARN] {msg}", file=sys.stderr)


def info(msg: str) -> None:
    """Write an info message to stderr."""
    print(f"[INFO] {msg}", file=sys.stderr)


def err(msg: str) -> None:
    """Write an error message to stderr."""
    print(f"[ERROR] {msg}", file=sys.stderr)


# ---------------------------------------------------------------------------
# Common text / selector helpers
# ---------------------------------------------------------------------------

def clean_text(value: str | None) -> str | None:
    """Collapse whitespace in *value*, return None if empty."""
    if not value:
        return None
    cleaned = re.sub(r"\s+", " ", value).strip()
    return cleaned if cleaned else None


def normalize_url(href: str | None, base: str = "") -> str | None:
    """Normalize a possibly-relative URL to absolute."""
    if not href:
        return None
    href = href.strip()
    if href.startswith("http://") or href.startswith("https://"):
        return href
    if href.startswith("//"):
        return f"https:{href}"
    if href.startswith("/") and base:
        base = base.rstrip("/")
        return f"{base}{href}"
    if base:
        base = base.rstrip("/")
        return f"{base}/{href.lstrip('/')}"
    return href


# ---------------------------------------------------------------------------
# Standard job-search result schema
# ---------------------------------------------------------------------------

@dataclass
class JobResult:
    title: str | None = None
    company: str | None = None
    location: str | None = None
    employment_type: str | None = None
    date_posted: str | None = None
    summary: str | None = None
    job_url: str | None = None
    source_id: str | None = None
    search_rank: int = 0


@dataclass
class SearchOutput:
    portal: str = ""
    query: str | None = None
    filters_requested: dict[str, str] = field(default_factory=dict)
    filters_applied: dict[str, str] = field(default_factory=dict)
    filters_unsupported: dict[str, str] = field(default_factory=dict)
    results: list[dict[str, Any]] = field(default_factory=list)
    pagination: dict[str, Any] = field(default_factory=lambda: {"pages_scanned": 0, "has_more": False})
    warnings: list[str] = field(default_factory=list)

    def add_result(self, r: JobResult) -> None:
        self.results.append(asdict(r))

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["results"] = self.results
        return d


# ---------------------------------------------------------------------------
# Standard job-detail schema
# ---------------------------------------------------------------------------

@dataclass
class DetailOutput:
    portal: str = ""
    job_url: str | None = None
    canonical_url: str | None = None
    source_id: str | None = None
    title: str | None = None
    company: str | None = None
    location: str | None = None
    employment_type: str | None = None
    work_arrangement: str | None = None
    date_posted: str | None = None
    salary: str | None = None
    description: str | None = None
    responsibilities: list[str] = field(default_factory=list)
    requirements: list[str] = field(default_factory=list)
    preferred_qualifications: list[str] = field(default_factory=list)
    benefits: list[str] = field(default_factory=list)
    application_method: str | None = None
    application_url: str | None = None
    company_description: str | None = None
    raw_sections: dict[str, str] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
