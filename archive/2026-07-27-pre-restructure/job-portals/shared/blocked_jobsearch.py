"""Standard blocked/not-supported jobsearch.py stub.

Usage:
    python jobsearch.py --query "software engineer" [--headed|--headless]
"""

from __future__ import annotations

import argparse
import sys

from shared import (
    SearchOutput,
    add_shared_args,
    emit_json,
    err,
    resolve_headless,
    parse_filters,
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Blocked portal search (stub)")
    add_shared_args(parser)
    args = parser.parse_args()

    headless = resolve_headless(args)
    portal_name = getattr(args, "portal", "unknown")
    filters_req = parse_filters(args.filters_arg, args.filters)

    out = SearchOutput(
        portal=portal_name,
        query=args.query,
        filters_requested=filters_req,
        filters_applied={},
        filters_unsupported={k: "Portal unavailable" for k in filters_req},
        pagination={"pages_scanned": 0, "has_more": False},
        warnings=["Portal is currently unavailable or blocked"],
    )

    emit_json(out.to_dict())
    sys.exit(0)


if __name__ == "__main__":
    main()
