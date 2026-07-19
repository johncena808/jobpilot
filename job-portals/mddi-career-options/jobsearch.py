"""Search MDDI Career Options on Careers@Gov and emit standardised JSON on stdout.

Usage:
    python jobsearch.py --query "manager" [--headed|--headless]
    python jobsearch.py --query "director" --filter employment_type=Full-Time --headless
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from urllib.parse import quote_plus

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "careers-gov"))
sys.path.insert(0, str(ROOT.parent))  # shared module

from shared import (
    SearchOutput,
    add_shared_args,
    emit_json,
    err,
    parse_filters,
    resolve_headless,
    close_browser,
)
from careers_gov_common import (
    SearchFilters,
    apply_filters as common_apply_filters,
    extract_search_payload,
    launch_browser as common_launch,
    wait_for_results,
)

PORTAL = "MDDI-Career-Options"
AGENCY = "Ministry of Digital Development and Information"

# Map from generic filter keys to SearchFilters fields.
_FILTER_MAP = {
    "employment_type": "employment_types",
    "organisation": "organisations",
    "job_function": "job_functions",
}


def build_search_url(keyword: str | None) -> str:
    url = f"https://jobs.careers.gov.sg/?a={quote_plus(AGENCY)}"
    return f"{url}&q={quote_plus(keyword)}" if keyword else url


def wait_for_agency_results(page) -> None:
    wait_for_results(page)
    try:
        page.locator("a.chakra-linkbox__overlay").first.wait_for(timeout=15000)
    except Exception:
        page.wait_for_timeout(5000)


def main() -> None:
    parser = argparse.ArgumentParser(description="Search MDDI Career Options jobs")
    add_shared_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    headless = resolve_headless(args)
    filters_req = parse_filters(args.filters_arg, args.filters)

    filters_obj = SearchFilters()
    filters_applied: dict[str, str] = {}
    filters_unsupported: dict[str, str] = {}

    for k, v in filters_req.items():
        target = _FILTER_MAP.get(k)
        if target == "employment_types":
            filters_obj.employment_types = [v]
            filters_applied[k] = v
        elif target == "organisations":
            filters_obj.organisations = [v]
            filters_applied[k] = v
        elif target == "job_functions":
            filters_obj.job_functions = [v]
            filters_applied[k] = v
        elif k == "sort_by":
            filters_obj.sort_by = v
            filters_applied[k] = v
        elif k == "relevant_experience":
            filters_obj.relevant_experience_required = [v]
            filters_applied[k] = v
        else:
            filters_unsupported[k] = "Portal does not expose this filter"

    warnings: list[str] = []

    p, browser, context, page = common_launch(headed=not headless)
    try:
        page.goto(build_search_url(args.query), wait_until="domcontentloaded", timeout=60000)
        wait_for_agency_results(page)

        # Attempt filter application; on failure mark filters as unsupported
        if any([filters_obj.employment_types, filters_obj.relevant_experience_required,
                filters_obj.organisations, filters_obj.job_functions, filters_obj.sort_by]):
            try:
                common_apply_filters(page, filters_obj)
                wait_for_agency_results(page)
            except Exception as exc:
                msg = f"Filter application failed: {exc}"
                err(msg)
                warnings.append(msg)
                for k in list(filters_applied):
                    filters_unsupported[k] = f"Could not apply filter: {exc}"
                    del filters_applied[k]

        raw = extract_search_payload(page, args.query, filters_obj)
        raw_results = raw.get("results", [])

        results_list = []
        for idx, card in enumerate(raw_results):
            results_list.append({
                "title": card.get("title"),
                "company": card.get("agency"),
                "location": None,
                "employment_type": card.get("employment_type"),
                "date_posted": card.get("closing_date"),
                "summary": None,
                "job_url": card.get("url"),
                "source_id": None,
                "search_rank": idx + 1,
            })

        out = SearchOutput(
            portal=PORTAL,
            query=args.query,
            filters_requested=filters_req,
            filters_applied=filters_applied,
            filters_unsupported=filters_unsupported,
            results=results_list,
            pagination={"pages_scanned": 1, "has_more": False},
            warnings=warnings,
        )
        emit_json(out.to_dict())

    except Exception as exc:
        err(f"Search failed: {exc}")
        sys.exit(1)
    finally:
        close_browser(p, browser, context)


if __name__ == "__main__":
    main()
