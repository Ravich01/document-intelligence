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
    facts_path: str = "samples/knowledge-base/product-facts.md"
    final_markdown_name: str = "draft-final.md"
    final_dita_name: str = "draft-final.dita"


SAMPLES = (
    DemoSample(
        name="sample-1-customer-support-wiki",
        source="samples/sample-1-customer-support-wiki.md",
        query="Northwind Support Hub Enterprise SLA ticket escalation Tier 2 ESC-99",
        required_chunks=("KB-02",),
        title="Escalate a Northwind Support Hub ticket",
        sections=(
            ("Overview", (
                "An active Enterprise SLA tier is required to escalate a ticket to Tier 2 Engineering. [KB-02]",
            )),
            ("Prerequisites", (
                "Confirm that the customer has an active Enterprise SLA tier. [KB-02]",
            )),
            ("Steps", (
                "Sign in to the Northwind Agent Console. [KB-02]",
                "Open the Ticket Queue and select the red flame icon next to the target ticket ID. [KB-02]",
                "Select Tier 2 Engineering from the escalation menu, then select Submit. [KB-02]",
                "Send canned response template ESC-99 after submission. [KB-02]",
            )),
            ("Example", (
                "Escalate an Enterprise-tier ticket and send template ESC-99. [KB-02]",
            )),
            ("Troubleshooting", (
                "Standard and Pro tiers do not create a Tier 2 queue item when escalation is attempted. [KB-02]",
            )),
        ),
        facts_path="samples/product-access.md",
    ),
    DemoSample(
        name="sample-2-supply-chain-transcript",
        source="samples/sample-2-supply-chain-transcript.txt",
        query="Supply Chain low stock Warehouse Rules SKU bulk CSV 5 MB $10,000 Finance Manager",
        required_chunks=("KB-03",),
        title="Review Northwind Supply Chain low-stock reordering",
        sections=(
            ("Overview", (
                "Northwind Supply Chain supports per-SKU reorder thresholds and bulk CSV imports. [KB-03]",
            )),
            ("Prerequisites", (
                "For a bulk import, prepare a CSV with sku_id, min_qty, and supplier_code columns. [KB-03]",
            )),
            ("Steps", (
                "Open Inventory > Warehouse Rules and set a minimum reorder threshold for each SKU. [KB-03]",
                "For bulk imports, upload a CSV file no larger than 5 MB with the required columns. [KB-03]",
                "Route purchase orders above $10,000 to a Finance Manager for approval. [KB-03]",
                "Send approved purchase orders to the configured vendor EDI endpoint. [KB-03]",
            )),
            ("Example", (
                "A purchase order at or below $10,000 releases automatically. [KB-03]",
            )),
            ("Troubleshooting", (
                "A bulk upload larger than 5 MB returns 413 Payload Too Large. [KB-03]",
            )),
        ),
        facts_path="samples/product-access.md",
    ),
    DemoSample(
        name="sample-3-retail-marketing",
        source="samples/sample-3-retail-marketing.txt",
        query="Northwind Retail POS Sync barcode scan inventory 2 seconds iOS 16 Android 13 curbside offline",
        required_chunks=("KB-04",),
        title="Review Northwind Retail POS Sync capabilities",
        sections=(
            ("Overview", (
                "Northwind Retail POS Sync updates online inventory after barcode scans and routes curbside orders to stores with available stock. [KB-04]",
            )),
            ("Prerequisites", (
                "Use an iPad running iOS 16 or later or an Android tablet running Android 13 or later. [KB-04]",
            )),
            ("Steps", (
                "Scan a barcode at a brick-and-mortar register. The online storefront inventory count updates within 2 seconds. [KB-04]",
                "Use curbside pickup routing to send online orders to the nearest store with available stock. [KB-04]",
                "Use a supported associate device: an iPad running iOS 16 or later or an Android tablet running Android 13 or later. [KB-04]",
                "When store Wi-Fi disconnects, the POS app queues sales transactions locally and syncs them when connectivity returns. [KB-04]",
            )),
            ("Example", (
                "A barcode scan updates online storefront inventory within 2 seconds. [KB-04]",
            )),
            ("Troubleshooting", (
                "When store Wi-Fi disconnects, the POS app queues sales locally and syncs them after connectivity returns. [KB-04]",
            )),
        ),
        facts_path="samples/product-access.md",
        final_markdown_name="final.md",
        final_dita_name="final.dita",
    ),
    DemoSample(
        name="sample-4-finance-reconciliation",
        source="samples/sample-4-finance-wiki.md",
        query="Finance month-end invoice reconciliation 2% $50 Finance_Controller CSV PDF",
        required_chunks=("KB-05",),
        title="Review Northwind Finance invoice reconciliation",
        sections=(
            ("Overview", (
                "Use the reconciliation queue to compare approved purchase orders, goods receipt notes, and vendor invoices for a billing period. [KB-05]",
            )),
            ("Prerequisites", (
                "Select a billing period and filter the reconciliation queue for Unmatched records. [KB-05]",
            )),
            ("Steps", (
                "Open Finance > Accounts Payable > Reconciliation Queue. [KB-05]",
                "Filter by Unmatched and select the billing period. [KB-05]",
                "Compare the approved purchase order, Goods Receipt Note, and Vendor Invoice for the selected period. [KB-05]",
                "Apply the variance rule: up to 2% or $50 (whichever is lower) is auto-approved; variances above $50 require Finance_Controller approval. [KB-05]",
                "Export the final reconciliation audit log as CSV or PDF. [KB-05]",
            )),
            ("Example", (
                "Export the final audit log as CSV or PDF after reviewing the reconciliation results. [KB-05]",
            )),
            ("Troubleshooting", (
                "A variance above $50 requires manual review and approval by a user with the Finance_Controller role. [KB-05]",
            )),
        ),
        facts_path="samples/product-access.md",
    ),
    DemoSample(
        name="sample-5-admin-transcript",
        source="samples/sample-5-admin-transcript.txt",
        query="Admin Center SAML 2.0 Single Sign-On Organization Owner Metadata URL role mapping",
        required_chunks=("KB-06",),
        title="Configure Northwind Admin Center single sign-on",
        sections=(
            ("Overview", (
                "Configure SAML single sign-on and map identity-provider groups to Northwind roles. [KB-06]",
            )),
            ("Prerequisites", (
                "You need Organization Owner permissions. [KB-06]",
            )),
            ("Steps", (
                "Open Settings > Security > Single Sign-On in Northwind Admin Center. [KB-06]",
                "Paste the identity provider's SAML 2.0 Metadata URL. [KB-06]",
                "Download the Northwind Service Provider certificate and upload it to the identity provider. [KB-06]",
                "Test authentication with a non-admin test account before enforcing SSO organization-wide. [KB-06]",
                "Map identity-provider groups to Support_Agent, Supply_Planner, Store_Manager, or Finance_Controller. [KB-06]",
            )),
            ("Example", (
                "Test SSO with a non-admin account before enabling it for the organization. [KB-06]",
            )),
            ("Troubleshooting", (
                "Role mapping changes take effect on the user's next sign-in. [KB-06]",
            )),
        ),
        facts_path="samples/product-access.md",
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
        for index, paragraph in enumerate(paragraphs, start=1):
            if heading == "Steps":
                paragraph = f"{index}. {paragraph}"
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

        retrieval = _tool_result(search_product_facts(
            sample.query,
            top_k=6,
            facts_path=sample.facts_path,
        ))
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
        dita_path = sample_out / sample.final_dita_name
        dita_path.write_text(_render_dita(sample), encoding="utf-8")

        after = _tool_result(validate_draft(
            str(verified_path),
            str(dita_path),
            facts_path=sample.facts_path,
        ))
        terminology = _tool_result(check_terminology(str(verified_path)))
        claims = _tool_result(verify_claims(str(verified_path), facts_path=sample.facts_path))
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

        final_markdown = sample_out / sample.final_markdown_name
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
            "facts_source": sample.facts_path,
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
    parser.add_argument("--out", default="outputs/KB/demo", help="Output directory (relative to repo root)")
    parser.add_argument(
        "--expected-out",
        default="expected-outputs/demo",
        help="Reference output directory (relative to repo root)",
    )
    args = parser.parse_args()
    run(REPO / args.out, REPO / args.expected_out)


if __name__ == "__main__":
    main()
