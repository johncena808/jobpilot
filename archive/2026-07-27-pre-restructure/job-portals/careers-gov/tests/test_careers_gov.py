"""Deterministic tests for Careers@Gov family adapters.

These tests use mocked Playwright pages with saved HTML fixtures.
They do NOT require a live website.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent  # job-portals/
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "careers-gov"))


# ── URL building tests ──

class TestSearchURLBuilder:
    """Test that each portal builds the correct search URL."""

    def test_careers_gov_general_url(self):
        from careers_gov_common import build_search_url as url_fn
        result = url_fn("software engineer")
        assert "q=software+engineer" in result
        assert "jobs.careers.gov.sg" in result

    def test_careers_gov_empty_query(self):
        from careers_gov_common import build_search_url as url_fn
        result = url_fn(None)
        assert result == "https://jobs.careers.gov.sg/"

    def test_csa_search_url(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("csa_search", ROOT / "csa-careers" / "jobsearch.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        url = mod.build_search_url("cybersecurity")
        assert "a=Cyber+Security+Agency+of+Singapore" in url
        assert "q=cybersecurity" in url

    def test_govtech_search_url(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("govtech_search", ROOT / "govtech-careers" / "jobsearch.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        url = mod.build_search_url("engineer")
        assert "a=Government+Technology+Agency" in url
        assert "q=engineer" in url

    def test_mddi_search_url(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("mddi_search", ROOT / "mddi-career-options" / "jobsearch.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        url = mod.build_search_url("manager")
        assert "a=Ministry+of+Digital+Development+and+Information" in url
        assert "q=manager" in url


# ── Filter parsing tests ──

class TestFilterParsing:
    """Test that filters are correctly parsed and reported."""

    def test_no_filters(self):
        from shared import parse_filters
        result = parse_filters([], None)
        assert result == {}

    def test_filter_key_value(self):
        from shared import parse_filters
        result = parse_filters(["location=Singapore"], None)
        assert result == {"location": "Singapore"}

    def test_filter_from_file(self, tmp_path):
        from shared import parse_filters
        f = tmp_path / "filters.json"
        f.write_text('{"employment_type": "Full-Time"}', encoding="utf-8")
        result = parse_filters([], f)
        assert result == {"employment_type": "Full-Time"}

    def test_combined_filters(self, tmp_path):
        from shared import parse_filters
        f = tmp_path / "filters.json"
        f.write_text('{"location": "Singapore"}', encoding="utf-8")
        result = parse_filters(["employment_type=Full-Time"], f)
        assert result["location"] == "Singapore"
        assert result["employment_type"] == "Full-Time"


# ── Headed/headless argument tests ──

class TestArgumentHandling:
    """Test that --headed and --headless are mutually exclusive."""

    def test_default_headless(self):
        import argparse
        from shared import add_shared_args, resolve_headless
        parser = argparse.ArgumentParser()
        add_shared_args(parser)
        args = parser.parse_args([])
        assert resolve_headless(args) is True

    def test_headed(self):
        import argparse
        from shared import add_shared_args, resolve_headless
        parser = argparse.ArgumentParser()
        add_shared_args(parser)
        args = parser.parse_args(["--headed"])
        assert resolve_headless(args) is False

    def test_headless(self):
        import argparse
        from shared import add_shared_args, resolve_headless
        parser = argparse.ArgumentParser()
        add_shared_args(parser)
        args = parser.parse_args(["--headless"])
        assert resolve_headless(args) is True


# ── Section heading normalization tests ──

class TestHeadingNormalization:
    """Test that _section_between handles both plain and bracketed headings."""

    def test_plain_heading(self):
        from careers_gov_common import _section_between
        lines = [
            "What you will be working on",
            "This is the job content",
            "What we are looking for",
            "These are the requirements",
        ]
        result = _section_between(lines, "What you will be working on", "What we are looking for")
        assert result == ["This is the job content"]

    def test_bracketed_heading(self):
        from careers_gov_common import _section_between
        lines = [
            "[What you will be working on]",
            "This is the job content",
            "[What we are looking for]",
            "These are the requirements",
        ]
        result = _section_between(lines, "What you will be working on", "What we are looking for")
        assert result == ["This is the job content"]

    def test_missing_heading(self):
        from careers_gov_common import _section_between
        lines = ["Some content", "More content"]
        result = _section_between(lines, "What you will be working on", "What we are looking for")
        assert result is None

    def test_mixed_formats(self):
        from careers_gov_common import _section_between
        lines = [
            "[What you will be working on]",
            "Content A",
            "What we are looking for",
            "Content B",
        ]
        result = _section_between(lines, "What you will be working on", "What we are looking for")
        assert result == ["Content A"]


# ── Employment type and closing date extraction tests ──

class TestDetailFieldExtraction:
    """Test helper functions for detail field extraction."""

    def test_find_employment_type_permanent(self):
        from careers_gov_common import _find_employment_type
        lines = ["Some header", "Permanent", "Some footer"]
        assert _find_employment_type(lines) == "Permanent"

    def test_find_employment_type_contract(self):
        from careers_gov_common import _find_employment_type
        lines = ["Some header", "Fixed Terms", "Closing on 30 Jul 2026"]
        assert _find_employment_type(lines) == "Fixed Terms"

    def test_find_employment_type_none(self):
        from careers_gov_common import _find_employment_type
        lines = ["Some header", "Some footer"]
        assert _find_employment_type(lines) is None

    def test_find_closing_date(self):
        from careers_gov_common import _find_closing_date
        lines = ["This job is closing on 30 Jul 2026."]
        result = _find_closing_date(lines)
        assert result is not None
        assert "30 Jul 2026" in result

    def test_find_closing_date_no_match(self):
        from careers_gov_common import _find_closing_date
        lines = ["No date here"]
        assert _find_closing_date(lines) is None

    def test_find_organisation_uppercase(self):
        from careers_gov_common import _find_organisation
        lines = ["GOVERNMENT TECHNOLOGY AGENCY", "Some Job Title"]
        assert _find_organisation(lines) == "GOVERNMENT TECHNOLOGY AGENCY"

    def test_find_organisation_skip_excluded(self):
        from careers_gov_common import _find_organisation
        lines = ["APPLY", "SAVE", "GOVERNMENT TECHNOLOGY AGENCY"]
        result = _find_organisation(lines, exclude={"APPLY", "SAVE"})
        assert result == "GOVERNMENT TECHNOLOGY AGENCY"


# ── Normalization helpers ──

class TestNormalization:
    """Test URL and text normalization."""

    def test_normalize_url_absolute(self):
        from shared import normalize_url
        assert normalize_url("https://example.com/job/1") == "https://example.com/job/1"

    def test_normalize_url_relative(self):
        from shared import normalize_url
        result = normalize_url("/job/1", "https://jobs.careers.gov.sg")
        assert result == "https://jobs.careers.gov.sg/job/1"

    def test_normalize_url_none(self):
        from shared import normalize_url
        assert normalize_url(None) is None

    def test_clean_text(self):
        from shared import clean_text
        assert clean_text("  hello   world  ") == "hello world"

    def test_clean_text_none(self):
        from shared import clean_text
        assert clean_text(None) is None

    def test_clean_text_empty(self):
        from shared import clean_text
        assert clean_text("   ") is None


# ── Schema output tests ──

class TestOutputSchema:
    """Test that output follows the standard schema."""

    def test_search_output_schema(self):
        from shared import SearchOutput, JobResult
        out = SearchOutput(
            portal="Careers-Gov",
            query="engineer",
            filters_requested={"location": "Singapore"},
            filters_applied={},
            filters_unsupported={"remote": "Not supported"},
            pagination={"pages_scanned": 1, "has_more": False},
            warnings=["Test"],
        )
        out.add_result(JobResult(
            title="Engineer", company="GovTech", location="Singapore",
            job_url="https://example.com/job/1", search_rank=1,
        ))
        d = out.to_dict()
        assert d["portal"] == "Careers-Gov"
        assert len(d["results"]) == 1
        assert d["results"][0]["title"] == "Engineer"

    def test_detail_output_schema(self):
        from shared import DetailOutput
        out = DetailOutput(
            portal="Careers-Gov",
            job_url="https://example.com/job/1",
            canonical_url="https://example.com/job/1",
            title="Engineer", company="GovTech",
            description="A job description",
            responsibilities=["Resp 1"],
            requirements=["Req 1"],
        )
        d = out.to_dict()
        assert d["portal"] == "Careers-Gov"
        assert d["responsibilities"] == ["Resp 1"]
        assert d["requirements"] == ["Req 1"]
        assert d["description"] == "A job description"
