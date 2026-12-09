#!/usr/bin/env python3
"""Run an offline, deterministic before/after documentation demo."""
import argparse
import json
import re
import shutil
import sys
import time
import xml.etree.ElementTree as ET
from dataclasses import dataclass, replace
from pathlib import Path
from xml.sax.saxutils import escape

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "mcp-server"))

from validator import (  # noqa: E402
    check_terminology,
    pmm_review,
    search_product_facts,
    validate_draft,
    verify_claims,
)
from validate_core import check_terminology_text, load_terms  # noqa: E402
from pmm_transform import PMM_TYPES, to_pmm  # noqa: E402
from transforms import dedupe_sentences, rebrand  # noqa: E402
from outputs import additive_update, archive_previous, snapshot  # noqa: E402
from dita import md_to_dita  # noqa: E402
from grammar_reports import propagate_to_draftbase, sync_sample_inventory  # noqa: E402
from feed_layout import find_input, kb_draft_dir, pmm_draft_dir  # noqa: E402

UPDATED = "2026-12-09"


@dataclass(frozen=True)
class DemoSample:
    name: str
    source: str
    query: str
    required_chunks: tuple[str, ...]
    title: str
    sections: tuple[tuple[str, tuple[str, ...]], ...]
    facts_path: str = "01-samples/knowledge-base/product-facts.md"
    final_markdown_name: str = "draft-final.md"
    final_dita_name: str = "draft-final.dita"


SAMPLES = (
    DemoSample(
        name="sample-1-customer-support-wiki",
        source="01-samples/sample-1-customer-support-wiki.md",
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
        facts_path="01-samples/knowledge-base/product-access.md",
    ),
    DemoSample(
        name="sample-2-supply-chain-transcript",
        source="01-samples/sample-2-supply-chain-transcript.txt",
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
        facts_path="01-samples/knowledge-base/product-access.md",
    ),
    DemoSample(
        name="sample-3-retail-marketing",
        source="01-samples/sample-3-retail-marketing.txt",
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
        facts_path="01-samples/knowledge-base/product-access.md",
    ),
    DemoSample(
        name="sample-4-finance-wiki",
        source="01-samples/sample-4-finance-wiki.md",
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
        facts_path="01-samples/knowledge-base/product-access.md",
    ),
    DemoSample(
        name="sample-5-admin-transcript",
        source="01-samples/sample-5-admin-transcript.txt",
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
        facts_path="01-samples/knowledge-base/product-access.md",
    ),
    DemoSample(
        name="general-kb-inputs",
        source="01-samples/engineering-transcripts/general-kb-inputs.txt",
        query="sign in Northwind App work email password two-step verification authenticator export project CSV PDF rows",
        required_chunks=("KB-01", "KB-03", "KB-05"),
        title="Sign in and export a project in the Northwind App",
        sections=(
            ("Overview", (
                "Sign in to the Northwind App, then export a project to a CSV or PDF file.",
            )),
            ("Prerequisites", (
                "A work email address and password. [KB-01]",
                "An authenticator app, if two-step verification is turned on. [KB-03]",
            )),
            ("Steps", (
                "Open the Northwind App sign-in page in your browser. [KB-01]",
                "Enter your work email address and password. [KB-01]",
                "Select Sign in. [KB-01]",
                "Open the project. [KB-05]",
                "Select Export. [KB-05]",
                "Choose CSV or PDF. [KB-05]",
            )),
            ("Example", (
                "Sign in with your work email address and password, open a project, select Export, and choose CSV. A CSV export supports up to 10,000 rows. [KB-05]",
            )),
            ("Troubleshooting", (
                "If five failed sign-in attempts lock your account, wait 15 minutes before you try again. [KB-01]",
                "If an export has more than 10,000 rows, split it into smaller exports by date range. [KB-05]",
            )),
        ),
    ),
    DemoSample(
        name="sample-2-wiki",
        source="01-samples/sample-2-wiki.md",
        query="forgot password reset link sign in Northwind App 30 minutes Forgot password work email",
        required_chunks=("KB-01", "KB-02"),
        title="Reset a forgotten password in the Northwind App",
        sections=(
            ("Overview", (
                "Reset your password from the sign-in page if you forget it.",
            )),
            ("Prerequisites", (
                "Access to your work email address. [KB-02]",
            )),
            ("Steps", (
                "Open the Northwind App sign-in page in your browser. [KB-01]",
                "Select Forgot password. [KB-02]",
                "Enter your work email address. [KB-02]",
                "Open the reset link within 30 minutes. [KB-02]",
            )),
            ("Example", (
                "Select Forgot password, enter your work email address, and open the reset link within 30 minutes. [KB-02]",
            )),
            ("Troubleshooting", (
                "If five failed sign-in attempts lock your account, wait 15 minutes before you try again. [KB-01]",
            )),
        ),
    ),
    DemoSample(
        name="pmm-transcripts",
        source="01-samples/pmm-transcripts.txt",
        query="export project CSV PDF 10,000 rows sign in work email password",
        required_chunks=("KB-05",),
        title="Export a project from the Northwind App",
        sections=(
            ("Overview", (
                "Export a project from the Northwind App to a CSV or PDF file.",
            )),
            ("Prerequisites", (
                "Sign in with your work email address and password. [KB-01]",
            )),
            ("Steps", (
                "Open the project. [KB-05]",
                "Select Export. [KB-05]",
                "Choose CSV or PDF. [KB-05]",
            )),
            ("Example", (
                "Open a project, select Export, and choose CSV. A CSV export supports up to 10,000 rows. [KB-05]",
            )),
            ("Troubleshooting", (
                "If an export has more than 10,000 rows, split it into smaller exports by date range. [KB-05]",
                "The source says sign-in takes seconds. No verified sign-in time is in the facts. [MISSING INFO - NEED HUMAN]",
            )),
        ),
    ),
)


# Confluence inputs (ProductInputs space, folder 163881). Each reuses the section set of the
# matching demo input, with its own name, source file, and PMM document type.
CONFLUENCE_INPUTS = (
    ("customer-support-ticket-escalation", "01-samples/wiki/customer-support-ticket-escalation.md",
     "sample-1-customer-support-wiki", "launch-brief"),
    ("finance-month-end-reconciliation", "01-samples/wiki/finance-month-end-reconciliation.md",
     "sample-4-finance-wiki", "launch-brief"),
    ("supply-chain-low-stock-reorder", "01-samples/engineering-transcripts/supply-chain-low-stock-reorder.txt",
     "sample-2-supply-chain-transcript", "sales-one-pager"),
    ("admin-sso-configuration", "01-samples/engineering-transcripts/admin-sso-configuration.txt",
     "sample-5-admin-transcript", "sales-one-pager"),
    ("retail-pos-sync-marketing", "01-samples/pmm-scripts/retail-pos-sync-marketing.txt",
     "sample-3-retail-marketing", "datasheet"),
)
_BASE = {sample.name: sample for sample in SAMPLES}
SAMPLES = SAMPLES + tuple(
    replace(_BASE[base], name=name, source=source) for name, source, base, _ in CONFLUENCE_INPUTS
)


PMM_TYPE_BY_SAMPLE = {
    "sample-1-customer-support-wiki": "launch-brief",
    "sample-2-supply-chain-transcript": "sales-one-pager",
    "sample-3-retail-marketing": "datasheet",
    "sample-4-finance-wiki": "launch-brief",
    "sample-5-admin-transcript": "sales-one-pager",
    "general-kb-inputs": "sales-one-pager",
    "sample-2-wiki": "launch-brief",
    "pmm-transcripts": "datasheet",
    **{name: pmm_type for name, _, _, pmm_type in CONFLUENCE_INPUTS},
}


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
            elif heading == "Prerequisites":
                paragraph = f"- {paragraph}"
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


MISSING = "[MISSING INFO - NEED HUMAN]"
STAGING = REPO / ".demo-staging"


def _cross_document_check(paths: list[Path], terms, banned) -> dict:
    """Rebranding across documents: every final file must pass the term rules."""
    flagged = {}
    for path in sorted(paths):
        found = check_terminology_text(path.read_text(encoding="utf-8"), terms=terms, banned=banned)
        if found["old_terms_found"] or found["banned_found"]:
            flagged[path.relative_to(REPO).as_posix()] = found
    return {"files_checked": len(paths), "files_with_violations": flagged}


def run(output_dir: Path, expected_dir: Path, pmm_dir: Path) -> list[dict]:
    """Regenerate KB and PMM outputs for every input in SAMPLES.

    Layout per input (folder named after the sample file's stem):
      <out>/<name>/draft-final.md, draft-final.dita       current deliverables
      <out>/<name>/drafts/draft-v1.md, draft-v2.md, review-report.json
      <out>/<name>/drafts/previous/<stamp>/...            superseded versions, kept when inputs change
    """
    started = time.perf_counter()
    terms, banned = load_terms()
    summaries, final_files, skipped = [], [], []
    shutil.rmtree(STAGING, ignore_errors=True)

    try:
        for sample in SAMPLES:
            # Look the input up by file stem under 01-samples/feed-*/ (the sample's declared path may be stale).
            source_path = find_input(Path(sample.source).stem)
            if source_path is None:
                print(f"SKIP {sample.name}: no 01-samples/feed-*/{Path(sample.source).stem}.* (renamed or moved?)")
                skipped.append(sample.name)
                continue
            source_text = source_path.read_text(encoding="utf-8")
            facts = sample.facts_path

            # ---- KB: stage candidates, validate, then publish ----
            stage = STAGING / sample.name
            stage.mkdir(parents=True)
            v2 = stage / "draft-v2.md"
            v2.write_text(_render_markdown(sample), encoding="utf-8")
            dita_stage = stage / sample.final_dita_name
            dita_stage.write_text(_render_dita(sample), encoding="utf-8")
            before = _tool_result(validate_draft(str(source_path)))

            retrieval = _tool_result(search_product_facts(sample.query, top_k=6, facts_path=facts))
            retrieved_ids = {chunk["id"] for chunk in retrieval.get("matches", [])}
            missing = sorted(set(sample.required_chunks) - retrieved_ids)
            if missing:
                raise RuntimeError(f"Local RAG did not retrieve required chunks for {sample.name}: {missing}")

            after = _tool_result(validate_draft(str(v2), str(dita_stage), facts_path=facts))
            term_check = _tool_result(check_terminology(str(v2)))
            claims = _tool_result(verify_claims(str(v2), facts_path=facts))
            dita_pass = after.get("checks", {}).get("dita_xml", {}).get("pass", False)
            gaps = v2.read_text(encoding="utf-8").count(MISSING)
            # Open gaps are a legitimate end state (NEEDS_HUMAN_EDIT); anything else failing is a bug.
            blocking = (
                term_check.get("violation_count") != 0
                or not claims.get("pass")
                or not dita_pass
                or (after.get("readiness") != "Ready" and gaps == 0)
            )
            if blocking:
                raise RuntimeError(
                    f"Final validation failed for {sample.name}: "
                    f"{json.dumps({'validation': after, 'terminology': term_check, 'claims': claims})}"
                )
            kb_status = "NEEDS_HUMAN_EDIT" if gaps else "PENDING_HUMAN_APPROVAL"
            kb_final_md = _render_markdown(sample, include_citations=False)

            kb_dir = kb_draft_dir(output_dir, sample.name)
            kb_final_md = additive_update(
                (kb_dir / "draft-final.md").read_text(encoding="utf-8")
                if (kb_dir / "draft-final.md").exists()
                else "",
                kb_final_md,
            )
            kb_final_dita = md_to_dita(kb_final_md)
            draft_v1_path = kb_dir / "drafts" / "draft-v1.md"
            draft_v2_path = kb_dir / "drafts" / "draft-v2.md"
            source_text = additive_update(
                draft_v1_path.read_text(encoding="utf-8") if draft_v1_path.exists() else "",
                source_text,
            )
            v2_text = additive_update(
                draft_v2_path.read_text(encoding="utf-8") if draft_v2_path.exists() else "",
                v2.read_text(encoding="utf-8"),
            )
            archive_previous(kb_dir, kb_final_md)
            (kb_dir / "drafts").mkdir(parents=True, exist_ok=True)
            (kb_dir / "drafts" / "draft-v1.md").write_text(source_text, encoding="utf-8")
            (kb_dir / "drafts" / "draft-v2.md").write_text(v2_text, encoding="utf-8")
            (kb_dir / "draft-final.md").write_text(kb_final_md, encoding="utf-8")
            (kb_dir / sample.final_dita_name).write_text(kb_final_dita, encoding="utf-8")
            kb_report = {
                "sample": sample.name,
                "source": sample.source,
                "facts_source": facts,
                "retrieved_chunks": sorted(retrieved_ids),
                "status": kb_status,
                "named_gaps": [l.strip() for l in kb_final_md.splitlines() if MISSING in l],
                "before": {"score": before.get("score"), "readiness": before.get("readiness")},
                "after": {
                    "score": after.get("score"),
                    "readiness": after.get("readiness"),
                    "terminology_violations": term_check.get("violation_count"),
                    "claims_traceable": claims.get("pass"),
                    "dita_well_formed": dita_pass,
                },
                "score_jump": after.get("score", 0) - before.get("score", 0),
            }
            (kb_dir / "drafts" / "review-report.json").write_text(json.dumps(kb_report, indent=2), encoding="utf-8")
            final_files += [kb_dir / "draft-final.md", kb_dir / sample.final_dita_name]

            # ---- PMM: transform the grounded KB draft into a marketing deliverable ----
            pmm_type = PMM_TYPE_BY_SAMPLE[sample.name]
            pmm_sections = PMM_TYPES[pmm_type]["sections"]
            pmm_draft = to_pmm(v2.read_text(encoding="utf-8"), pmm_type, UPDATED)
            pmm_final = dedupe_sentences(rebrand(pmm_draft, terms))
            pmm_before = pmm_review(source_text, pmm_sections, REPO / facts)

            pmm_dir_sample = pmm_draft_dir(pmm_dir, sample.name)
            pmm_final_path = pmm_dir_sample / "draft-final.md"
            pmm_final = additive_update(
                pmm_final_path.read_text(encoding="utf-8") if pmm_final_path.exists() else "",
                pmm_final,
            )
            pmm_after = pmm_review(pmm_final, pmm_sections, REPO / facts)
            pmm_v1_path = pmm_dir_sample / "drafts" / "draft-v1.md"
            pmm_v2_path = pmm_dir_sample / "drafts" / "draft-v2.md"
            pmm_source_text = additive_update(
                pmm_v1_path.read_text(encoding="utf-8") if pmm_v1_path.exists() else "",
                source_text,
            )
            pmm_draft = additive_update(
                pmm_v2_path.read_text(encoding="utf-8") if pmm_v2_path.exists() else "",
                pmm_draft,
            )
            archive_previous(pmm_dir_sample, pmm_final)
            (pmm_dir_sample / "drafts").mkdir(parents=True, exist_ok=True)
            (pmm_dir_sample / "drafts" / "draft-v1.md").write_text(pmm_source_text, encoding="utf-8")
            (pmm_dir_sample / "drafts" / "draft-v2.md").write_text(pmm_draft, encoding="utf-8")
            (pmm_dir_sample / "draft-final.md").write_text(pmm_final, encoding="utf-8")
            pmm_report = {
                "sample": sample.name,
                "doc_type": pmm_type,
                "kb_source": (kb_dir / "drafts" / "draft-v2.md").relative_to(REPO).as_posix(),
                "facts_source": facts,
                "status": pmm_after["status"],
                "named_gaps": pmm_after["named_gaps"],
                "before": {"score": pmm_before["score"], "readiness": pmm_before["readiness"]},
                "after": {"score": pmm_after["score"], "readiness": pmm_after["readiness"]},
                "checks": pmm_after["checks"],
            }
            (pmm_dir_sample / "drafts" / "review-report.json").write_text(json.dumps(pmm_report, indent=2), encoding="utf-8")
            final_files.append(pmm_dir_sample / "draft-final.md")

            summaries.append({"kb": kb_report, "pmm": pmm_report})
            print(
                f"{sample.name}: KB {kb_report['before']['score']} -> {kb_report['after']['score']} "
                f"{kb_status} | DITA {'PASS' if dita_pass else 'FAIL'} "
                f"| PMM {PMM_TYPES[pmm_type]['label']} {pmm_before['score']} -> {pmm_after['score']} {pmm_after['status']}"
            )
    finally:
        shutil.rmtree(STAGING, ignore_errors=True)

    cross_document = _cross_document_check(final_files, terms, banned)
    elapsed = time.perf_counter() - started
    summary = {
        "offline": True,
        "elapsed_seconds": round(elapsed, 3),
        "01-samples": summaries,
        "skipped_inputs": skipped,
        "cross_document_terminology": cross_document,
    }
    summary_path = output_dir.parent / "run-summary.json"  # 02-draftbase/run-summary.json
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    for sample in SAMPLES:
        kb_sample = kb_draft_dir(output_dir, sample.name)
        if kb_sample.exists():
            snapshot(kb_sample, expected_dir / "KB" / sample.name)
        pmm_sample = pmm_draft_dir(pmm_dir, sample.name)
        if pmm_sample.exists():
            snapshot(pmm_sample, expected_dir / "PMM" / sample.name)
    shutil.copy2(summary_path, expected_dir / "run-summary.json")
    sync_sample_inventory()
    propagate_to_draftbase()

    print(f"Cross-document terminology: {cross_document['files_checked']} files, "
          f"{len(cross_document['files_with_violations'])} with violations.")
    print(f"Completed offline run in {elapsed:.3f}s (no LLM or network calls).")
    return summaries


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="02-draftbase/KB", help="KB output directory (relative to repo root)")
    parser.add_argument("--pmm-out", default="02-draftbase/PMM", help="PMM output directory (relative to repo root)")
    parser.add_argument("--expected-out", default="expected-outputs", help="Reference snapshot directory (relative to repo root)")
    args = parser.parse_args()
    run(REPO / args.out, REPO / args.expected_out, REPO / args.pmm_out)


if __name__ == "__main__":
    main()
