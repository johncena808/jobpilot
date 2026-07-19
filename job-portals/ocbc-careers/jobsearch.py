"""Search OCBC Careers jobs and emit standardised JSON on stdout.

Usage:
    python jobsearch.py --query "engineer" [--headed|--headless]
    python jobsearch.py --query "analyst" --filter country=Singapore --headless
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))  # shared module

from shared import (
    JobResult,
    SearchOutput,
    add_shared_args,
    emit_json,
    err,
    parse_filters,
    resolve_headless,
)
from ocbc_common import (
    SearchFilters,
    accept_cookies,
    apply_filters,
    build_search_url,
    close_browser,
    launch_browser,
    parse_search_results,
    wait_for_results,
)

PORTAL = "OCBC-Careers"

# Map from generic filter keys to SearchFilters field names.
_FILTER_MAP: dict[str, str] = {
    "country": "countries",
    "location": "locations",
    "organization": "organizations",
    "job_function": "job_functions",
    "contract_type": "contract_types",
    "time_type": "time_types",
    "remote_type": "remote_types",
}


def main() -> None:
    parser = argparse.ArgumentParser(description="Search OCBC Careers jobs")
    add_shared_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    headless = resolve_headless(args)
    filters_req = parse_filters(args.filters_arg, args.filters)

    filters_obj = SearchFilters()
    filters_applied: dict[str, str] = {}
    filters_unsupported: dict[str, str] = {}

    for k, v in filters_req.items():
        target = _FILTER_MAP.get(k)
        if target == "countries":
            filters_obj.countries = [v]
            filters_applied[k] = v
        elif target == "locations":
            filters_obj.locations = [v]
            filters_applied[k] = v
        elif target == "organizations":
            filters_obj.organizations = [v]
            filters_applied[k] = v
        elif target == "job_functions":
            filters_obj.job_functions = [v]
            filters_applied[k] = v
        elif target == "contract_types":
            filters_obj.contract_types = [v]
            filters_applied[k] = v
        elif target == "time_types":
            filters_obj.time_types = [v]
            filters_applied[k] = v
        elif target == "remote_types":
            filters_obj.remote_types = [v]
            filters_applied[k] = v
        else:
            filters_unsupported[k] = "Portal does not expose this filter"

    p, context, page = launch_browser(headed=not headless)
    try:
        page.goto(build_search_url(args.query), wait_until="domcontentloaded", timeout=60000)
        wait_for_results(page)
        accept_cookies(page)
        apply_filters(page, filters_obj)
        wait_for_results(page)

        raw = parse_search_results(page, args.query, filters_obj)
        raw_results = raw.get("results", [])

        out = SearchOutput(
            portal=PORTAL,
            query=args.query,
            filters_requested=filters_req,
            filters_applied=filters_applied,
            filters_unsupported=filters_unsupported,
            pagination={"pages_scanned": 1, "has_more": False},
            warnings=[],
        )

        for idx, card in enumerate(raw_results):
            out.add_result(
                JobResult(
                    title=card.get("title"),
                    company=card.get("company"),
                    location=card.get("locations"),
                    employment_type=None,
                    date_posted=card.get("posted_on"),
                    summary=None,
                    job_url=card.get("url"),
                    source_id=card.get("requisition_id"),
                    search_rank=idx + 1,
                )
            )

        emit_json(out.to_dict())

    except Exception as exc:
        err(f"Search failed: {exc}")
        sys.exit(1)
    finally:
        close_browser(p, context)


if __name__ == "__main__":
    main()
