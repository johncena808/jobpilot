"""Search JPMorganChase Careers and emit standardised JSON on stdout.

Usage:
    python jobsearch.py --query "engineer" [--headed|--headless]
    python jobsearch.py --query "developer" --filter location=Singapore --headless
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
    normalize_url,
    parse_filters,
    resolve_headless,
)
from jpmc_common import (
    SearchFilters,
    build_search_url,
    extract_search,
    launch,
    wait,
)

PORTAL = "JPMorganChase-Careers"
SITE_ROOT = "https://jpmc.fa.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001"


def main() -> None:
    parser = argparse.ArgumentParser(description="Search JPMorganChase Careers jobs")
    add_shared_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    headless = resolve_headless(args)
    filters_req = parse_filters(args.filters_arg, args.filters)

    # Extract location from filters; mark everything else as unsupported.
    location = filters_req.pop("location", None)
    applied = {}
    if location:
        applied["location"] = location
    unsupported = dict(filters_req)

    jpmc_filters = SearchFilters(location=location)

    p, browser, context, page = launch(headed=not headless)
    try:
        page.goto(
            build_search_url(args.query, jpmc_filters),
            wait_until="domcontentloaded",
            timeout=60000,
        )
        wait(page)
        payload = extract_search(page, args.query, jpmc_filters)

        out = SearchOutput(
            portal=PORTAL,
            query=args.query,
            filters_requested={**applied, **unsupported},
            filters_applied=applied,
            filters_unsupported=unsupported,
            pagination={"pages_scanned": 1, "has_more": False},
        )

        for idx, item in enumerate(payload.get("results", [])):
            job_url = normalize_url(item.get("url"), SITE_ROOT)
            out.add_result(
                JobResult(
                    title=item.get("title"),
                    company="JPMorganChase",
                    location=item.get("location"),
                    summary=item.get("summary"),
                    job_url=job_url,
                    source_id=item.get("job_id"),
                    search_rank=idx + 1,
                )
            )

        emit_json(out.to_dict())

    except Exception as exc:
        err(f"Search failed: {exc}")
        sys.exit(1)
    finally:
        context.close()
        browser.close()
        p.stop()


if __name__ == "__main__":
    main()
