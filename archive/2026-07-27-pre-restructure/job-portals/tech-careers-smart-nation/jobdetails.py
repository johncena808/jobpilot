"""Tech-Careers-Smart-Nation job detail stub — portal is currently CloudFront 403; site unreachable."""

from __future__ import annotations

import argparse
import sys

from shared import DetailOutput, add_detail_args, emit_json


PORTAL = "Tech-Careers-Smart-Nation"


def main() -> None:
    parser = argparse.ArgumentParser(description="Tech-Careers-Smart-Nation detail (blocked)")
    add_detail_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    out = DetailOutput(
        portal=PORTAL,
        job_url=args.url,
        canonical_url=args.url,
        warnings=["CloudFront 403; site unreachable"],
    )
    emit_json(out.to_dict())
    sys.exit(0)


if __name__ == "__main__":
    main()
