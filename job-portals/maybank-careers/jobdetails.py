"""Maybank-Careers job detail stub — portal is currently Playwright navigation timed out; portal unreachable."""

from __future__ import annotations

import argparse
import sys

from shared import DetailOutput, add_detail_args, emit_json


PORTAL = "Maybank-Careers"


def main() -> None:
    parser = argparse.ArgumentParser(description="Maybank-Careers detail (blocked)")
    add_detail_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    out = DetailOutput(
        portal=PORTAL,
        job_url=args.url,
        canonical_url=args.url,
        warnings=["Playwright navigation timed out; portal unreachable"],
    )
    emit_json(out.to_dict())
    sys.exit(0)


if __name__ == "__main__":
    main()
