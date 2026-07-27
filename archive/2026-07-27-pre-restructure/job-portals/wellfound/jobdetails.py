"""Wellfound job detail stub — portal is currently Empty page rendered in both headed and headless modes."""

from __future__ import annotations

import argparse
import sys

from shared import DetailOutput, add_detail_args, emit_json


PORTAL = "Wellfound"


def main() -> None:
    parser = argparse.ArgumentParser(description="Wellfound detail (blocked)")
    add_detail_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    out = DetailOutput(
        portal=PORTAL,
        job_url=args.url,
        canonical_url=args.url,
        warnings=["Empty page rendered in both headed and headless modes"],
    )
    emit_json(out.to_dict())
    sys.exit(0)


if __name__ == "__main__":
    main()
