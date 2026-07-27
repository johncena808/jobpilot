"""HSBC-Careers job detail stub — portal is currently Overview page with location selector; no direct job search surface."""

from __future__ import annotations

import argparse
import sys

from shared import DetailOutput, add_detail_args, emit_json


PORTAL = "HSBC-Careers"


def main() -> None:
    parser = argparse.ArgumentParser(description="HSBC-Careers detail (blocked)")
    add_detail_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    out = DetailOutput(
        portal=PORTAL,
        job_url=args.url,
        canonical_url=args.url,
        warnings=["Overview page with location selector; no direct job search surface"],
    )
    emit_json(out.to_dict())
    sys.exit(0)


if __name__ == "__main__":
    main()
