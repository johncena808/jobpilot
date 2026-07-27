"""Credit-Agricole-CIB-Careers job detail stub — portal is currently Careers overview with teaser links only; no vacancy list."""

from __future__ import annotations

import argparse
import sys

from shared import DetailOutput, add_detail_args, emit_json


PORTAL = "Credit-Agricole-CIB-Careers"


def main() -> None:
    parser = argparse.ArgumentParser(description="Credit-Agricole-CIB-Careers detail (blocked)")
    add_detail_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    out = DetailOutput(
        portal=PORTAL,
        job_url=args.url,
        canonical_url=args.url,
        warnings=["Careers overview with teaser links only; no vacancy list"],
    )
    emit_json(out.to_dict())
    sys.exit(0)


if __name__ == "__main__":
    main()
