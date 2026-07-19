"""GrabJobs Singapore job detail adapter — blocked by Cloudflare."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from shared import DetailOutput, add_detail_args, emit_json, launch_browser, close_browser

PORTAL = "GrabJobs-Singapore"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    add_detail_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    out = DetailOutput(
        portal=PORTAL,
        job_url=args.url,
        canonical_url=args.url,
        warnings=["Detail page blocked by Cloudflare protection"],
    )
    emit_json(out.to_dict())


if __name__ == "__main__":
    main()
