"""DSTA Careers search — public API, no Playwright needed."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))  # shared module

from dsta_common import search_jobs
from shared import JobResult, SearchOutput, add_shared_args, emit_json, err, parse_filters


PORTAL = "DSTA Careers"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    add_shared_args(parser, default_portal=PORTAL)
    args = parser.parse_args()
    filters_req = parse_filters(args.filters_arg, args.filters)

    try:
        payload = search_jobs(args.query)
    except Exception as exc:
        err(f"Search failed: {exc}")
        sys.exit(1)

    out = SearchOutput(
        portal=PORTAL,
        query=args.query,
        filters_requested=filters_req,
        filters_applied={},
        filters_unsupported={k: "API does not support filters" for k in filters_req},
        pagination={
            "pages_scanned": 1,
            "has_more": bool(
                payload.get("total_available") and payload["total_available"] > len(payload.get("results", []))
            ),
        },
    )

    for i, item in enumerate(payload.get("results", []), start=1):
        out.add_result(
            JobResult(
                title=item.get("title"),
                company=item.get("company"),
                location=item.get("location"),
                employment_type=item.get("employment_type"),
                date_posted=item.get("open_date"),
                job_url=item.get("url"),
                source_id=item.get("job_id"),
                search_rank=i,
            )
        )

    emit_json(out.to_dict())


if __name__ == "__main__":
    main()
