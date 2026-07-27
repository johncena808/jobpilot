"""Run sequential headless searches across all available job portal adapters.

Each bundle searches every portal one at a time, aggregates the results, selects
up to three jobs at random, and retrieves their details through the matching
portal adapter. The final report is printed as JSON on stdout.

Example:
    python run_job_portal_bundles.py
    python run_job_portal_bundles.py --bundle software-engineering --seed 7
    python run_job_portal_bundles.py --portal ocbc-careers --max-bundles 2
    python run_job_portal_bundles.py --dry-run
"""

from __future__ import annotations

import argparse
import contextlib
import importlib.util
import io
import json
import random
import sys
import time
import traceback
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from types import ModuleType
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
DEFAULT_DETAILS_PER_BUNDLE = 3
DEFAULT_MAX_BUNDLES = 6


@dataclass(frozen=True)
class JobBundle:
    identifier: str
    industry: str
    query: str


JOB_BUNDLES = (
    JobBundle("software-engineering", "Technology", "software engineer"),
    JobBundle("data-and-ai", "Data and Artificial Intelligence", "data scientist"),
    JobBundle("cybersecurity", "Cybersecurity", "cybersecurity analyst"),
    JobBundle("finance-and-risk", "Finance and Risk", "financial analyst"),
    JobBundle("product-and-business", "Product and Business", "product manager"),
    JobBundle("operations-and-projects", "Operations and Projects", "project manager"),
)


def progress(message: str) -> None:
    """Write human-readable lifecycle progress without corrupting JSON stdout."""
    timestamp = datetime.now().astimezone().strftime("%H:%M:%S")
    print(f"[{timestamp}] {message}", file=sys.stderr, flush=True)


def terminal_json(label: str, payload: Any) -> None:
    """Print an immediate, labeled JSON payload without corrupting the final report."""
    timestamp = datetime.now().astimezone().strftime("%H:%M:%S")
    print(f"[{timestamp}] {label}", file=sys.stderr, flush=True)
    print(
        json.dumps(payload, indent=2, ensure_ascii=False, default=str),
        file=sys.stderr,
        flush=True,
    )


def performance_template(portal: str) -> dict[str, Any]:
    return {
        "portal": portal,
        "search": {
            "attempted": 0,
            "passed": 0,
            "no_results": 0,
            "failed": 0,
            "total_seconds": 0.0,
            "average_seconds": 0.0,
            "min_seconds": None,
            "max_seconds": None,
        },
        "details": {
            "attempted": 0,
            "passed": 0,
            "failed": 0,
            "total_seconds": 0.0,
            "average_seconds": 0.0,
            "min_seconds": None,
            "max_seconds": None,
        },
        "total_seconds": 0.0,
    }


def record_performance(
    section: dict[str, Any],
    status: str,
    elapsed_seconds: float,
) -> None:
    section["attempted"] += 1
    status_key = "passed" if status == "ok" else status
    if status_key not in section:
        status_key = "failed"
    section[status_key] += 1
    section["total_seconds"] += elapsed_seconds
    section["average_seconds"] = section["total_seconds"] / section["attempted"]
    if section["min_seconds"] is None or elapsed_seconds < section["min_seconds"]:
        section["min_seconds"] = elapsed_seconds
    if section["max_seconds"] is None or elapsed_seconds > section["max_seconds"]:
        section["max_seconds"] = elapsed_seconds


def finalize_performance(performance: dict[str, Any]) -> dict[str, Any]:
    finalized = dict(performance)
    for section_name in ("search", "details"):
        section = dict(finalized[section_name])
        for field in ("total_seconds", "average_seconds", "min_seconds", "max_seconds"):
            if section[field] is not None:
                section[field] = round(section[field], 3)
        finalized[section_name] = section
    finalized["total_seconds"] = round(
        finalized["search"]["total_seconds"] + finalized["details"]["total_seconds"],
        3,
    )
    return finalized


class AdapterFailure(RuntimeError):
    """An adapter import, execution, or output-contract failure."""


def adapter_directories() -> list[Path]:
    """Return directories that expose both standardized adapter entrypoints."""
    return sorted(
        (
            directory
            for directory in ROOT.iterdir()
            if directory.is_dir()
            and (directory / "jobsearch.py").is_file()
            and (directory / "jobdetails.py").is_file()
        ),
        key=lambda directory: directory.name,
    )


def load_adapter_module(path: Path, kind: str) -> ModuleType:
    """Load a hyphenated portal file as an isolated Python module."""
    module_name = f"jobpilot_adapter_{path.parent.name.replace('-', '_')}_{kind}"
    cached = sys.modules.get(module_name)
    if cached is not None:
        return cached

    progress(f"[IMPORT] Loading {path.parent.name}/{path.name}")
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))

    specification = importlib.util.spec_from_file_location(module_name, path)
    if specification is None or specification.loader is None:
        raise AdapterFailure(f"Could not create import specification for {path}")

    module = importlib.util.module_from_spec(specification)
    sys.modules[module_name] = module
    try:
        specification.loader.exec_module(module)
    except Exception as error:
        sys.modules.pop(module_name, None)
        progress(f"[IMPORT FAIL] {path.parent.name}/{path.name}: {error}")
        raise AdapterFailure(f"Import failed for {path}: {error}") from error
    progress(f"[IMPORT PASS] Loaded {path.parent.name}/{path.name}")
    return module


def invoke_main(module: ModuleType, arguments: list[str], label: str) -> tuple[int, str, str]:
    """Invoke an adapter main function while capturing its CLI streams."""
    main = getattr(module, "main", None)
    if not callable(main):
        raise AdapterFailure(f"{label} does not expose a callable main()")

    original_argv = sys.argv
    stdout = io.StringIO()
    stderr = io.StringIO()
    exit_code = 0
    emit_json = getattr(module, "emit_json", None)
    original_emit_defaults = getattr(emit_json, "__defaults__", None)
    if callable(emit_json) and original_emit_defaults:
        emit_json.__defaults__ = (stdout, *original_emit_defaults[1:])
    sys.argv = [label, *arguments]
    try:
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            try:
                main()
            except SystemExit as exit_signal:
                value = exit_signal.code
                exit_code = value if isinstance(value, int) else 1
    except Exception as error:
        exit_code = 1
        stderr.write("".join(traceback.format_exception_only(type(error), error)))
    finally:
        if callable(emit_json) and original_emit_defaults is not None:
            emit_json.__defaults__ = original_emit_defaults
        sys.argv = original_argv

    return exit_code, stdout.getvalue(), stderr.getvalue()


def parse_adapter_output(stdout: str, label: str) -> dict[str, Any]:
    """Parse the adapter's JSON-only stdout contract."""
    text = stdout.strip()
    if not text:
        raise AdapterFailure(f"{label} returned empty stdout")
    try:
        payload = json.loads(text)
    except json.JSONDecodeError as error:
        raise AdapterFailure(f"{label} returned invalid JSON: {error}") from error
    if not isinstance(payload, dict):
        raise AdapterFailure(f"{label} returned JSON {type(payload).__name__}, expected an object")
    return payload


def failure_record(
    error: Exception | str,
    *,
    exit_code: int | None = None,
    stderr: str = "",
) -> dict[str, Any]:
    """Create a consistent error object without hiding the original cause."""
    return {
        "status": "failed",
        "error_type": type(error).__name__ if isinstance(error, Exception) else "AdapterFailure",
        "error": str(error),
        "exit_code": exit_code,
        "stderr": stderr.strip(),
    }


def search_portal(
    portal: Path,
    search_module: ModuleType,
    bundle: JobBundle,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Run one headless search and return its report plus normalized jobs."""
    label = f"{portal.name}/jobsearch.py"
    arguments = ["--query", bundle.query, "--headless"]
    progress(
        f"[SEARCH START] portal={portal.name} bundle={bundle.identifier} "
        f"role={bundle.query!r} mode=headless"
    )
    try:
        exit_code, stdout, stderr = invoke_main(search_module, arguments, label)
        payload = parse_adapter_output(stdout, label)
        results = payload.get("results", [])
        if not isinstance(results, list):
            raise AdapterFailure(f"{label} returned a non-list results field")

        normalized: list[dict[str, Any]] = []
        for result in results:
            if not isinstance(result, dict):
                continue
            job = dict(result)
            job["portal"] = portal.name
            normalized.append(job)

        status = "ok" if exit_code == 0 and normalized else "no_results"
        if exit_code != 0:
            status = "failed"
        if status == "ok":
            progress(f"[SEARCH PASS] portal={portal.name} results={len(normalized)}")
        elif status == "no_results":
            progress(f"[SEARCH EMPTY] portal={portal.name} results=0")
        else:
            progress(f"[SEARCH FAIL] portal={portal.name} exit_code={exit_code}")
        terminal_json(
            f"[SEARCH RESULTS] portal={portal.name} bundle={bundle.identifier}",
            normalized,
        )
        report = {
            "portal": portal.name,
            "bundle": bundle.identifier,
            "query": bundle.query,
            "status": status,
            "exit_code": exit_code,
            "result_count": len(normalized),
            "results": normalized,
            "warnings": payload.get("warnings", []),
            "stderr": stderr.strip(),
        }
        return report, normalized
    except Exception as error:
        progress(f"[SEARCH FAIL] portal={portal.name}: {error}")
        return {
            "portal": portal.name,
            "bundle": bundle.identifier,
            "query": bundle.query,
            **failure_record(error),
            "result_count": 0,
            "results": [],
        }, []


def job_url(job: dict[str, Any]) -> str | None:
    """Find a usable URL across the standardized and legacy result shapes."""
    for key in ("job_url", "canonical_url", "url", "link"):
        value = job.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    return None


def unique_jobs(results: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Deduplicate jobs by portal and canonical URL."""
    unique: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()
    for result in results:
        url = job_url(result)
        portal = str(result.get("portal", ""))
        if not url:
            continue
        key = (portal, url)
        if key in seen:
            continue
        seen.add(key)
        unique.append(result)
    return unique


def detail_job(
    portal: Path,
    details_module: ModuleType,
    job: dict[str, Any],
) -> dict[str, Any]:
    """Run one headless detail extraction for a selected job."""
    url = job_url(job)
    if not url:
        progress(f"[DETAIL SKIP] portal={portal.name} reason=missing_job_url")
        return {
            "status": "failed",
            "error_type": "MissingJobUrl",
            "error": "Selected search result has no usable job URL",
            "job": job,
        }

    label = f"{portal.name}/jobdetails.py"
    progress(f"[DETAIL START] portal={portal.name} url={url}")
    try:
        exit_code, stdout, stderr = invoke_main(
            details_module,
            ["--url", url, "--headless"],
            label,
        )
        payload = parse_adapter_output(stdout, label)
        terminal_json(f"[JOB DETAILS] portal={portal.name} url={url}", payload)
        if exit_code == 0:
            title = payload.get("title") or job.get("title") or "untitled"
            progress(f"[DETAIL PASS] portal={portal.name} title={title!r}")
        else:
            progress(f"[DETAIL FAIL] portal={portal.name} exit_code={exit_code}")
        return {
            "status": "ok" if exit_code == 0 else "failed",
            "portal": portal.name,
            "job_url": url,
            "exit_code": exit_code,
            "job": job,
            "details": payload,
            "stderr": stderr.strip(),
        }
    except Exception as error:
        progress(f"[DETAIL FAIL] portal={portal.name}: {error}")
        return {
            "portal": portal.name,
            "job_url": url,
            "job": job,
            **failure_record(error),
        }


def select_bundles(identifier: str | None, max_bundles: int) -> list[JobBundle]:
    selected = list(JOB_BUNDLES)
    if identifier:
        selected = [bundle for bundle in selected if bundle.identifier == identifier]
        if not selected:
            valid = ", ".join(bundle.identifier for bundle in JOB_BUNDLES)
            raise ValueError(f"Unknown bundle {identifier!r}; choose one of: {valid}")
    return selected[:max_bundles]


def run(args: argparse.Namespace) -> dict[str, Any]:
    portals = adapter_directories()
    if args.portal:
        portals = [portal for portal in portals if portal.name == args.portal]
        if not portals:
            raise ValueError(f"Unknown portal directory: {args.portal}")

    bundles = select_bundles(args.bundle, args.max_bundles)
    progress(
        f"[START] headless sequential run portals={len(portals)} "
        f"bundles={len(bundles)} details_per_bundle={args.details_per_bundle} seed={args.seed}"
    )
    progress("[MODE] Each search and detail retrieval runs one at a time; no profiles are used")
    report: dict[str, Any] = {
        "started_at": datetime.now(timezone.utc).isoformat(),
        "headless": True,
        "parallel": False,
        "seed": args.seed,
        "details_per_bundle": args.details_per_bundle,
        "portals": [portal.name for portal in portals],
        "bundles": [],
    }
    performance = {portal.name: performance_template(portal.name) for portal in portals}

    if args.dry_run:
        progress(f"[DRY RUN] Discovered {len(portals)} portal adapters")
        report["status"] = "dry_run"
        report["bundle_definitions"] = [bundle.__dict__ for bundle in bundles]
        return report

    randomizer = random.Random(args.seed)
    for bundle in bundles:
        progress(
            f"[BUNDLE START] {bundle.identifier} industry={bundle.industry!r} "
            f"role={bundle.query!r}"
        )
        bundle_report: dict[str, Any] = {
            "bundle": bundle.__dict__,
            "portal_searches": [],
            "selected_jobs": [],
            "job_details": [],
        }
        all_results: list[dict[str, Any]] = []

        for portal in portals:
            progress(f"[PORTAL START] Going to {portal.name} for bundle={bundle.identifier}")
            search_started = time.perf_counter()
            try:
                search_module = load_adapter_module(portal / "jobsearch.py", "search")
                search_report, results = search_portal(portal, search_module, bundle)
            except Exception as error:
                search_report = {
                    "portal": portal.name,
                    "bundle": bundle.identifier,
                    "query": bundle.query,
                    **failure_record(error),
                    "result_count": 0,
                    "results": [],
                }
                results = []
            search_elapsed = time.perf_counter() - search_started
            record_performance(
                performance[portal.name]["search"],
                search_report.get("status", "failed"),
                search_elapsed,
            )
            performance[portal.name]["total_seconds"] += search_elapsed
            progress(
                f"[TIMING] portal={portal.name} bundle={bundle.identifier} "
                f"search_seconds={search_elapsed:.3f}"
            )
            bundle_report["portal_searches"].append(search_report)
            all_results.extend(results)

        candidates = unique_jobs(all_results)
        selected = randomizer.sample(candidates, min(args.details_per_bundle, len(candidates)))
        progress(
            f"[COLLECT] bundle={bundle.identifier} unique_results={len(candidates)} "
            f"selected_for_details={len(selected)}"
        )
        bundle_report["aggregated_result_count"] = len(candidates)
        bundle_report["selected_jobs"] = selected

        for selected_job in selected:
            portal_name = str(selected_job.get("portal", ""))
            portal = next((item for item in portals if item.name == portal_name), None)
            if portal is None:
                bundle_report["job_details"].append(
                    {
                        **failure_record(f"No adapter directory for result portal {portal_name!r}"),
                        "job": selected_job,
                    }
                )
                continue
            detail_started = time.perf_counter()
            try:
                details_module = load_adapter_module(portal / "jobdetails.py", "details")
                detail_report = detail_job(portal, details_module, selected_job)
            except Exception as error:
                detail_report = {
                    **failure_record(error),
                    "portal": portal.name,
                    "job": selected_job,
                }
            detail_elapsed = time.perf_counter() - detail_started
            record_performance(
                performance[portal.name]["details"],
                detail_report.get("status", "failed"),
                detail_elapsed,
            )
            performance[portal.name]["total_seconds"] += detail_elapsed
            progress(
                f"[TIMING] portal={portal.name} bundle={bundle.identifier} "
                f"detail_seconds={detail_elapsed:.3f}"
            )
            bundle_report["job_details"].append(detail_report)

        detail_passes = sum(item.get("status") == "ok" for item in bundle_report["job_details"])
        detail_failures = len(bundle_report["job_details"]) - detail_passes
        progress(
            f"[BUNDLE END] {bundle.identifier} details_passed={detail_passes} "
            f"details_failed={detail_failures}"
        )
        report["bundles"].append(bundle_report)

    report["portal_performance"] = [
        finalize_performance(performance[portal.name]) for portal in portals
    ]
    terminal_json("[PERFORMANCE REPORT]", report["portal_performance"])
    report["status"] = "completed"
    report["completed_at"] = datetime.now(timezone.utc).isoformat()
    search_count = sum(len(bundle["portal_searches"]) for bundle in report["bundles"])
    detail_count = sum(len(bundle["job_details"]) for bundle in report["bundles"])
    progress(f"[COMPLETE] searches={search_count} detail_attempts={detail_count}")
    return report


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--portal", help="Run only one portal directory")
    parser.add_argument(
        "--bundle",
        choices=[bundle.identifier for bundle in JOB_BUNDLES],
        help="Run only one predefined role/industry bundle",
    )
    parser.add_argument("--max-bundles", type=int, default=DEFAULT_MAX_BUNDLES)
    parser.add_argument("--details-per-bundle", type=int, default=DEFAULT_DETAILS_PER_BUNDLE)
    parser.add_argument("--seed", type=int, help="Seed random job selection for reproducibility")
    parser.add_argument("--dry-run", action="store_true", help="List discovered adapters and bundles without browsing")
    args = parser.parse_args()
    if args.max_bundles < 1:
        parser.error("--max-bundles must be at least 1")
    if args.details_per_bundle < 1:
        parser.error("--details-per-bundle must be at least 1")
    return args


def main() -> None:
    try:
        report = run(parse_args())
    except Exception as error:
        progress(f"[FATAL] {type(error).__name__}: {error}")
        report = {
            "status": "failed",
            "error_type": type(error).__name__,
            "error": str(error),
        }
    print(json.dumps(report, indent=2, ensure_ascii=False, default=str))


if __name__ == "__main__":
    main()
