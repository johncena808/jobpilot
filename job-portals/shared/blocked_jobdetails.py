"""Standard blocked/not-supported jobdetails.py stub.

Usage:
    python jobdetails.py --url "https://..." [--headed|--headless]
"""

from __future__ import annotations

import argparse
import sys

from shared import (
    DetailOutput,
    add_detail_args,
    emit_json,
    err,
    resolve_headless,
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Blocked portal detail (stub)")
    add_detail_args(parser)
    args = parser.parse_args()

    portal_name = getattr(args, "portal", "unknown")

    out = DetailOutput(
        portal=portal_name,
        job_url=args.url,
        canonical_url=args.url,
        warnings=["Portal is currently unavailable or blocked"],
    )

    emit_json(out.to_dict())
    sys.exit(0)


if __name__ == "__main__":
    main()
