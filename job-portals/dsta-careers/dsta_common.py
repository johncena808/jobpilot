"""Shared helpers for DSTA Careers search and detail extraction."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any
import html
import json
import re
import urllib.request

ROOT = Path(__file__).resolve().parent
DEFAULT_SEARCH_OUTPUT = ROOT / "output" / "search_results.json"
DEFAULT_DETAIL_OUTPUT = ROOT / "output" / "job_details.json"
LIST_API = "https://careersearch.dsta.gov.sg/roboroy/api/v1/microsites/experienced-professionals/list?skip=0&limit=50&orderKey=open_date:desc"


def _text(value: str | None) -> str | None:
    if not value:
        return None
    value = re.sub(r"<[^>]+>", " ", value)
    value = html.unescape(value)
    return re.sub(r"\s+", " ", value).strip() or None


def _api_json(url: str) -> dict[str, Any]:
    with urllib.request.urlopen(url, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def _matches(job: dict[str, Any], keyword: str | None) -> bool:
    if not keyword:
        return True
    haystack = " ".join(str(job.get(k) or "") for k in ("jobName", "companyName", "countryName", "hourTypeName"))
    terms = [term.lower() for term in re.findall(r"[a-zA-Z0-9]+", keyword) if len(term) > 2]
    return any(term in haystack.lower() for term in terms)


def search_jobs(keyword: str | None) -> dict[str, Any]:
    data = _api_json(LIST_API)
    jobs = []
    for item in data.get("jobs", []):
        src = item.get("_source") or {}
        if not _matches(src, keyword):
            continue
        job_id = str(src.get("jobId") or item.get("_id") or "")
        jobs.append(
            {
                "url": f"https://careersearch.dsta.gov.sg/public/r/job/{job_id}?siteId=NaN&micrositeId=experienced-professionals" if job_id else None,
                "job_id": job_id or None,
                "title": src.get("jobName"),
                "company": src.get("companyName"),
                "location": src.get("countryName"),
                "employment_type": src.get("hourTypeName"),
                "minimum_experience": src.get("minExp"),
                "maximum_experience": src.get("maxExp"),
                "open_date": src.get("openDate"),
                "close_date": src.get("closeDate"),
            }
        )
    return {
        "source": "DSTA Careers",
        "captured_at": datetime.now(timezone.utc).isoformat(),
        "query": keyword,
        "url": "https://careersearch.dsta.gov.sg/",
        "result_count": len(jobs),
        "total_available": data.get("count"),
        "results": jobs,
    }


def detail_for_url(job_url: str) -> dict[str, Any]:
    match = re.search(r"/public/r/job/(\d+)", job_url)
    if not match:
        raise ValueError("DSTA detail expects a /public/r/job/{id} URL")
    job_id = match.group(1)
    api_url = f"https://careersearch.dsta.gov.sg/roboroy/api/v1/jobs/{job_id}?jobId={job_id}"
    data = _api_json(api_url)
    jobs = data.get("jobs") or []
    if not jobs:
        raise RuntimeError(f"DSTA API returned no job for {job_id}")
    job = jobs[0]
    title = (job.get("jobname") or {}).get("nameName") or f"DSTA job {job_id}"
    overview = _text(job.get("jobDesc") or job.get("jobDescRaw"))
    requirements = _text(job.get("jobReq") or job.get("jobReqRaw"))
    location = ((job.get("office") or {}).get("address") or {}).get("country") or (job.get("country") or {}).get("countryFull")
    return {
        "source": "DSTA Careers",
        "captured_at": datetime.now(timezone.utc).isoformat(),
        "url": job_url,
        "api_url": api_url,
        "job_id": job_id,
        "title": title,
        "location": location,
        "employment_type": (job.get("term") or {}).get("termName"),
        "time_type": (job.get("hourtype") or {}).get("typeName"),
        "overview": overview,
        "requirements": requirements,
        "description": "\n\n".join(part for part in [overview, requirements] if part),
    }
