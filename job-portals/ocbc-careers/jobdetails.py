"""Export structured details from one OCBC Careers posting to stdout.

Usage:
    python jobdetails.py --url "https://ocbc.wd102.myworkdayjobs.com/..." [--headed|--headless]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))  # shared module

from shared import (
    DetailOutput,
    add_detail_args,
    emit_json,
    err,
    resolve_headless,
)
from ocbc_common import (
    accept_cookies,
    close_browser,
    extract_detail,
    launch_browser,
)

PORTAL = "OCBC-Careers"


def main() -> None:
    parser = argparse.ArgumentParser(description="Get OCBC Careers job details")
    add_detail_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    headless = resolve_headless(args)

    p, context, page = launch_browser(headed=not headless)
    try:
        page.goto(args.url, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(4500)
        accept_cookies(page)
        page.wait_for_timeout(1000)

        payload = extract_detail(page)

        out = DetailOutput(
            portal=PORTAL,
            job_url=payload.get("url", args.url),
            canonical_url=payload.get("url", args.url),
            source_id=payload.get("job_requisition_id"),
            title=payload.get("title"),
            company=None,
            location=payload.get("locations"),
            employment_type=payload.get("time_type"),
            work_arrangement=payload.get("remote_type"),
            date_posted=payload.get("posted_on"),
            salary=None,
            description=payload.get("description"),
            responsibilities=[],
            requirements=[],
            preferred_qualifications=[],
            benefits=[],
            application_method=None,
            application_url=payload.get("apply_url"),
            company_description=None,
            raw_sections=payload.get("sections", {}),
            metadata={},
            warnings=[],
        )
        emit_json(out.to_dict())

    except Exception as exc:
        err(f"Detail extraction failed: {exc}")
        sys.exit(1)
    finally:
        close_browser(p, context)


if __name__ == "__main__":
    main()
