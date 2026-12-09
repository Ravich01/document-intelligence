#!/usr/bin/env python3
"""Run an offline, deterministic before/after documentation demo."""
import argparse
import json
import re
import shutil
import sys
import time
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path
from xml.sax.saxutils import escape

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "mcp-server"))

from validator import (  # noqa: E402
    check_terminology,
    search_product_facts,
    validate_draft,
    verify_claims,
)


@dataclass(frozen=True)
class DemoSample:
    name: str
    source: str
    query: str
    required_chunks: tuple[str, ...]
    title: str
    sections: tuple[tuple[str, tuple[str, ...]], ...]


SAMPLES = (
    DemoSample(
        name="sample-1-wiki",
        source="samples/sample-2-wiki.md",
        query="Northwind App sign in account lockout password reset project export CSV PDF",
        required_chunks=("KB-01", "KB-02", "KB-05"),
        title="Sign in and export a project",
        sections=(
            ("Overview", (
                "Sign in to Northwind App and export a project as CSV or PDF. [KB-01] [KB-05]",
            )),
            ("Prerequisites", (
                "Have your work email address and password. [KB-01]",
            )),
            ("Steps", (
                "Open the Northwind App sign-in page, enter your work email address and password, and select Sign in. [KB-01]",
                "If you forget your password, select Forgot password, enter your work email address, and use the reset link within 30 minutes. [KB-02]",
                "Open the project, select Export, and choose CSV or PDF. [KB-05]",
                "If the CSV contains more than 10,000 rows, split the export by date range. [KB-05]",
            )),
            ("Example", (
                "Export a project as a CSV or PDF file. [KB-05]",
            )),
            ("Troubleshooting", (
                "After five failed sign-in attempts, wait 15 minutes before trying again. [KB-01]",
            )),
        ),
    ),
    DemoSample(
        name="sample-2-transcript",
        source="samples/sample-1-transcript.txt",
        query="Northwind App sign in two-step verification QR code password reset project export",
        required_chunks=("KB-01", "KB-02", "KB-03", "KB-05"),
        title="Sign in and secure your account",
        sections=(
            ("Overview", (
                "Sign in to Northwind App, enable two-step verification, and export a project. [KB-01] [KB-03] [KB-05]",
            )),
            ("Prerequisites", (
                "Have your work email address and password, an authenticator app, and a project to export. [KB-01] [KB-03] [KB-05]",
            )),
            ("Steps", (
                "Open the Northwind App sign-in page, enter your work email address and password, and select Sign in. [KB-01]",
                "Go to Settings > Security > Two-step verification and select Turn on. Scan the QR code with an authenticator app, then enter the six-digit code. [KB-03]",
                "If you forget your password, select Forgot password, enter your work email address, and use the reset link within 30 minutes. [KB-02]",
                "Open the project, select Export, and choose CSV or PDF. [KB-05]",
            )),
            ("Example", (
                "Export the project as CSV or PDF. CSV exports support up to 10,000 rows. [KB-05]",
            )),
            ("Troubleshooting", (
                "After five failed sign-in attempts, wait 15 minutes before trying again. [KB-01]",
            )),
        ),
    ),
)


def _tool_result(result: str) -> dict:
    data = json.loads(result)
    if "error" in data:
        raise RuntimeError(data["error"])
    return data


def _render_markdown(sample: DemoSample, include_citations: bool = True) -> str:
    lines = [f"# {sample.title}", "", "Version: 1.0", "Last updated: 2026-12-09"]
    for heading, paragraphs in sample.sections:
        lines.extend(("", f"## {heading}", ""))
        for paragraph in paragraphs:
            lines.append(re.sub(r"\s*\[KB-\d+\]", "", paragraph) if not include_citations else paragraph)
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def _render_dita(sample: DemoSample, include_citations: bool = True) -> str:
    root = ET.Element("task", {"id": sample.name})
    ET.SubElement(root, "title").text = sample.title
    body = ET.SubElement(root, "taskbody")

    for heading, paragraphs in sample.sections:
        text = [p if include_citations else re.sub(r"\s*\[KB-\d+\]", "", p) for p in paragraphs]
        if heading == "Overview":
            shortdesc = ET.SubElement(root, "shortdesc")
            shortdesc.text = text[0]
        elif heading == "Prerequisites":
            prereq = ET.SubElement(body, "prereq")
            for item in text:
                ET.SubElement(prereq, "p").text = item
        elif heading == "Steps":
            steps = ET.SubElement(body, "steps")
            for item in text:
                step = ET.SubElement(steps, "step")
                ET.SubElement(step, "cmd").text = item
        else:
            section = ET.SubElement(body, "context" if heading == "Example" else "postreq")
            section.set("outputclass", heading.lower())
            for item in text:
                ET.SubElement(section, "p").text = item

    xml_text = ET.tostring(root, encoding="unicode", short_empty_elements=True)
    xml_text = re.sub(
        r"`([^`]+)`",
        lambda match: f"<codeph>{escape(match.group(1))}</codeph>",
        xml_text,
    )
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + xml_text + "\n"


def _copy_expected(source_dir: Path, expected_dir: Path) -> None:
    expected_dir.mkdir(parents=True, exist_ok=True)
    for path in source_dir.iterdir():
        if path.is_file():
            shutil.copy2(path, expected_dir / path.name)


def run(output_dir: Path, expected_dir: Path) -> list[dict]:
    started = time.perf_counter()
    summaries = []

    for sample in SAMPLES:
        source_path = REPO / sample.source
        if not source_path.is_file():
            raise FileNotFoundError(f"Demo source not found: {sample.source}")

        sample_out = output_dir / sample.name
        sample_out.mkdir(parents=True, exist_ok=True)
        source_text = source_path.read_text(encoding="utf-8")
        raw_path = sample_out / "draft-v1.md"
        raw_path.write_text(source_text, encoding="utf-8")
        before = _tool_result(validate_draft(str(raw_path)))

        retrieval = _tool_result(search_product_facts(sample.query, top_k=6))
        retrieved_ids = {
            chunk["id"] for chunk in retrieval.get("matches", [])
        }
        missing = sorted(set(sample.required_chunks) - retrieved_ids)
        if missing:
            raise RuntimeError(
                f"Local RAG did not retrieve required chunks for {sample.name}: {missing}"
            )

        verified_path = sample_out / "draft-v2.md"
        verified_path.write_text(_render_markdown(sample), encoding="utf-8")
        dita_path = sample_out / "draft-final.dita"
        dita_path.write_text(_render_dita(sample), encoding="utf-8")

        after = _tool_result(validate_draft(str(verified_path), str(dita_path)))
        terminology = _tool_result(check_terminology(str(verified_path)))
        claims = _tool_result(verify_claims(str(verified_path)))
        dita_pass = after.get("checks", {}).get("dita_xml", {}).get("pass", False)
        if (
            after.get("readiness") != "Ready"
            or terminology.get("violation_count") != 0
            or not claims.get("pass")
            or not dita_pass
        ):
            raise RuntimeError(
                f"Final validation failed for {sample.name}: "
                f"{json.dumps({'validation': after, 'terminology': terminology, 'claims': claims})}"
            )

        final_markdown = sample_out / "draft-final.md"
        final_markdown.write_text(
            _render_markdown(sample, include_citations=False),
            encoding="utf-8",
        )
        dita_path.write_text(
            _render_dita(sample, include_citations=False),
            encoding="utf-8",
        )

        report = {
            "sample": sample.name,
            "source": sample.source,
            "retrieved_chunks": sorted(retrieved_ids),
            "before": {
                "score": before.get("score"),
                "readiness": before.get("readiness"),
            },
            "after": {
                "score": after.get("score"),
                "readiness": after.get("readiness"),
                "terminology_violations": terminology.get("violation_count"),
                "claims_traceable": claims.get("pass"),
                "dita_well_formed": dita_pass,
            },
            "score_jump": after.get("score", 0) - before.get("score", 0),
            "validated_draft": verified_path.name,
            "final_markdown": final_markdown.name,
            "final_dita": dita_path.name,
        }
        report_path = sample_out / "review-report.json"
        report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
        _copy_expected(sample_out, expected_dir / sample.name)
        summaries.append(report)
        print(
            f"{sample.name}: {report['before']['score']} -> {report['after']['score']} "
            f"({report['score_jump']:+}) | {report['after']['readiness']} "
            f"| DITA {'PASS' if dita_pass else 'FAIL'}"
        )

    elapsed = time.perf_counter() - started
    summary_path = output_dir / "demo-summary.json"
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text(json.dumps({
        "offline": True,
        "elapsed_seconds": round(elapsed, 3),
        "samples": summaries,
    }, indent=2), encoding="utf-8")
    shutil.copy2(summary_path, expected_dir / "demo-summary.json")
    print(f"Completed offline demo in {elapsed:.3f}s (no LLM or network calls).")
    return summaries


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="outputs/demo", help="Output directory (relative to repo root)")
    parser.add_argument(
        "--expected-out",
        default="expected-outputs/demo",
        help="Reference output directory (relative to repo root)",
    )
    args = parser.parse_args()
    run(REPO / args.out, REPO / args.expected_out)


if __name__ == "__main__":
    main()
