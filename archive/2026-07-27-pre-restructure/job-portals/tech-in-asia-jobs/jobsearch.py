"""Search Tech in Asia Jobs and output standardized search results.

Usage:
    python jobsearch.py --query "software engineer" [--headed|--headless]
    python jobsearch.py --query "engineer" --filter locations=Singapore --filter employment_types=Full-Time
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

from tech_in_asia_common import (
    SearchFilters,
    apply_location_filters,
    apply_modal_filters,
    build_search_url,
    extract_search_payload,
    launch_browser,
    wait_for_results,
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    add_shared_args(parser, default_portal="Tech in Asia Jobs")
    args = parser.parse_args()

    filters_dict = parse_filters(args.filters_arg, args.filters)

    # Build portal-native filters from standard key-value pairs
    portal_filters = SearchFilters(
        locations=filters_dict.get("locations", "").split(",")
        if filters_dict.get("locations")
        else [],
        minimum_salary=int(filters_dict["minimum_salary"]) if "minimum_salary" in filters_dict else None,
        job_types=filters_dict.get("job_types", "").split(",")
        if filters_dict.get("job_types")
        else [],
        job_functions=filters_dict.get("job_functions", "").split(",")
        if filters_dict.get("job_functions")
        else [],
        years_of_experience=filters_dict.get("years_of_experience", "").split(",")
        if filters_dict.get("years_of_experience")
        else [],
        exclude_keywords=filters_dict.get("exclude_keywords", "").split(",")
        if filters_dict.get("exclude_keywords")
        else [],
    )

    supported_keys = {
        "locations", "minimum_salary", "job_types",
        "job_functions", "years_of_experience", "exclude_keywords",
    }
    unsupported = {k: v for k, v in filters_dict.items() if k not in supported_keys}

    headed = not resolve_headless(args)
    playwright, browser, context, page = launch_browser(headed)
    try:
        page.goto(build_search_url(args.query), wait_until="domcontentloaded", timeout=60000)
        wait_for_results(page)
        apply_location_filters(page, portal_filters.locations)
        apply_modal_filters(page, portal_filters)
        wait_for_results(page)

        payload = extract_search_payload(page, args.query, portal_filters)

        out = SearchOutput(
            portal="Tech in Asia Jobs",
            query=args.query,
            filters_requested=filters_dict,
            filters_applied={k: v for k, v in filters_dict.items() if k in supported_keys},
            filters_unsupported=unsupported,
            pagination={"pages_scanned": 1, "has_more": False},
        )

        for rank, item in enumerate(payload.get("results", []), 1):
            out.add_result(
                JobResult(
                    title=item.get("title"),
                    company=item.get("company"),
                    location=item.get("location"),
                    employment_type=item.get("employment_type"),
                    date_posted=item.get("posted"),
                    job_url=item.get("url"),
                    search_rank=rank,
                )
            )

        emit_json(out.to_dict())
    except Exception as exc:
        err(f"Search failed: {exc}")
        sys.exit(1)
    finally:
        context.close()
        browser.close()
        playwright.stop()


if __name__ == "__main__":
    main()
