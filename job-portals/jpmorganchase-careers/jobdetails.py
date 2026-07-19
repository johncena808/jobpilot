"""Export structured details from one JPMorganChase Careers posting.

Usage:
    python jobdetails.py --url "https://jpmc.fa.oraclecloud.com/..." [--headed|--headless]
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
from jpmc_common import extract_detail, launch, wait

PORTAL = "JPMorganChase-Careers"


def main() -> None:
    parser = argparse.ArgumentParser(description="Get JPMorganChase Careers job details")
    add_detail_args(parser, default_portal=PORTAL)
    args = parser.parse_args()

    headless = resolve_headless(args)

    p, browser, context, page = launch(headed=not headless)
    try:
        page.goto(args.url, wait_until="domcontentloaded", timeout=60000)
        wait(page)
        payload = extract_detail(page)

        raw_sections = {}
        if payload.get("job_information"):
            raw_sections["job_information"] = payload["job_information"]
        if payload.get("body_text"):
            raw_sections["body_text"] = payload["body_text"]

        out = DetailOutput(
            portal=PORTAL,
            job_url=payload.get("url", args.url),
            canonical_url=payload.get("url", args.url),
            source_id=None,
            title=payload.get("title"),
            company="JPMorganChase",
            location=payload.get("location"),
            employment_type=None,
            work_arrangement=None,
            date_posted=None,
            salary=None,
            description=payload.get("description"),
            responsibilities=[],
            requirements=[],
            preferred_qualifications=[],
            benefits=[],
            application_method=None,
            application_url=args.url if payload.get("has_apply_button") else None,
            company_description=payload.get("about_us"),
            raw_sections=raw_sections,
            metadata={
                "has_apply_button": payload.get("has_apply_button"),
            },
            warnings=[],
        )
        emit_json(out.to_dict())

    except Exception as exc:
        err(f"Detail extraction failed: {exc}")
        sys.exit(1)
    finally:
        context.close()
        browser.close()
        p.stop()


if __name__ == "__main__":
    main()
