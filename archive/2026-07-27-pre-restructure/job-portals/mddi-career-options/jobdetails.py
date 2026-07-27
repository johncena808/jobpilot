"""Export structured details from one MDDI Career Options posting to stdout.

Usage:
    python jobdetails.py --url "https://jobs.careers.gov.sg/..." [--headed|--headless]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "careers-gov"))
sys.path.insert(0, str(ROOT.parent))  # shared module

from shared import (
    DetailOutput,
    add_detail_args,
    emit_json,
    err,
    resolve_headless,
    close_browser,
)
from careers_gov_common import (
    launch_browser as common_launch,
    parse_detail_payload,
)

PORTAL = "MDDI-Career-Options"


def main() -> None:
    parser = argparse.ArgumentParser(description="Get MDDI Career Options job details")
    add_detail_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    headless = resolve_headless(args)

    p, browser, context, page = common_launch(headed=not headless)
    try:
        page.goto(args.url, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(5000)

        payload = parse_detail_payload(page)

        description = None
        if payload.get("role_summary"):
            if isinstance(payload["role_summary"], list):
                description = "\n".join(payload["role_summary"])
            else:
                description = str(payload["role_summary"])
        elif payload.get("responsibilities"):
            resp = payload["responsibilities"]
            if isinstance(resp, list):
                description = "\n".join(resp)
            else:
                description = str(resp)

        company_description = None
        if payload.get("about_organisation"):
            if isinstance(payload["about_organisation"], list):
                company_description = "\n".join(payload["about_organisation"])
            else:
                company_description = str(payload["about_organisation"])

        responsibilities = payload.get("responsibilities") or []
        if isinstance(responsibilities, str):
            responsibilities = [responsibilities]

        requirements = payload.get("requirements") or []
        if isinstance(requirements, str):
            requirements = [requirements]

        out = DetailOutput(
            portal=PORTAL,
            job_url=payload.get("url", args.url),
            canonical_url=payload.get("url", args.url),
            source_id=None,
            title=payload.get("title"),
            company=payload.get("organisation"),
            location=None,
            employment_type=payload.get("employment_type"),
            work_arrangement=None,
            date_posted=payload.get("closing_date"),
            salary=None,
            description=description,
            responsibilities=responsibilities,
            requirements=requirements,
            preferred_qualifications=[],
            benefits=[],
            application_method=None,
            application_url=payload.get("apply_url"),
            company_description=company_description,
            raw_sections={},
            metadata={},
            warnings=[],
        )
        emit_json(out.to_dict())

    except Exception as exc:
        err(f"Detail extraction failed: {exc}")
        sys.exit(1)
    finally:
        close_browser(p, browser, context)


if __name__ == "__main__":
    main()
