"""DSTA Careers job detail — public API, no Playwright needed."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))  # shared module

from dsta_common import detail_for_url
from shared import DetailOutput, add_detail_args, emit_json, err


PORTAL = "DSTA Careers"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    add_detail_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    try:
        payload = detail_for_url(args.url)
    except Exception as exc:
        err(f"Detail fetch failed: {exc}")
        sys.exit(1)

    # Split requirements text into paragraphs for the list schema
    req_text = payload.get("requirements")
    requirements_list = [p.strip() for p in req_text.split("\n\n") if p.strip()] if req_text else []

    out = DetailOutput(
        portal=PORTAL,
        job_url=args.url,
        canonical_url=payload.get("url"),
        source_id=payload.get("job_id"),
        title=payload.get("title"),
        location=payload.get("location"),
        employment_type=payload.get("employment_type"),
        description=payload.get("description"),
        requirements=requirements_list,
        raw_sections={
            "overview": payload.get("overview") or "",
            "requirements": payload.get("requirements") or "",
        },
        metadata={
            "api_url": payload.get("api_url"),
            "time_type": payload.get("time_type"),
        },
    )
    emit_json(out.to_dict())


if __name__ == "__main__":
    main()
