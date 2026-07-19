"""Tech-Careers-Smart-Nation job search stub — portal is currently CloudFront 403; site unreachable."""

from __future__ import annotations

import argparse
import sys

from shared import SearchOutput, add_shared_args, emit_json, parse_filters


PORTAL = "Tech-Careers-Smart-Nation"


def main() -> None:
    parser = argparse.ArgumentParser(description="Tech-Careers-Smart-Nation search (blocked)")
    add_shared_args(parser, default_portal=PORTAL)
    args = parser.parse_args()
    filters_req = parse_filters(args.filters_arg, args.filters)

    out = SearchOutput(
        portal=PORTAL,
        query=args.query,
        filters_requested=filters_req,
        filters_applied={},
        filters_unsupported={k: "CloudFront 403; site unreachable" for k in filters_req},
        pagination={"pages_scanned": 0, "has_more": False},
        warnings=["CloudFront 403; site unreachable"],
    )
    emit_json(out.to_dict())
    sys.exit(0)


if __name__ == "__main__":
    main()
