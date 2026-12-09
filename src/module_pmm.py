"""Generate the five PMM deliverables for each canonical module KB draft."""
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "mcp-server"))
sys.path.insert(0, str(REPO / "src"))

from feed_layout import find_draft_dir  # noqa: E402
from outputs import additive_update, archive_previous  # noqa: E402
from pmm_transform import PMM_TYPES, to_pmm  # noqa: E402
from validator import pmm_review  # noqa: E402

MODULE_SOURCES = {
    "general": "general-kb-inputs",
    "customer-support": "customer-support-ticket-escalation",
    "supply-chain": "supply-chain-low-stock-reorder",
    "retail": "retail-pos-sync-marketing",
    "finance": "finance-month-end-reconciliation",
    "admin": "admin-sso-configuration",
}

MODULE_DELIVERABLE_TYPES = (
    "positioning-messaging-house",
    "buyers-guide",
    "sales-datasheet",
    "competitive-battlecard",
    "launch-brief",
)


def generate_module_pmm(
    kb_root: Path = REPO / "02-draftbase" / "KB",
    pmm_root: Path = REPO / "02-draftbase" / "PMM",
    repo_root: Path = REPO,
) -> int:
    """Create five grounded, approval-gated PMM drafts for each canonical module."""
    generated_count = 0
    for module, kb_name in MODULE_SOURCES.items():
        kb_dir = find_draft_dir(kb_root, kb_name)
        if kb_dir is None:
            raise FileNotFoundError(f"No KB draft folder named '{kb_name}' under {kb_root}")
        kb_source = kb_dir / "drafts" / "draft-v2.md"
        kb_report_path = kb_dir / "drafts" / "review-report.json"
        if not kb_source.is_file() or not kb_report_path.is_file():
            raise FileNotFoundError(f"Missing reviewed KB draft or report for module '{module}': {kb_dir}")

        kb_report = json.loads(kb_report_path.read_text(encoding="utf-8"))
        facts_source = kb_report.get("facts_source")
        if not facts_source:
            raise ValueError(f"KB review report for module '{module}' has no facts_source")
        facts_path = repo_root / facts_source
        if not facts_path.is_file():
            raise FileNotFoundError(f"Facts source for module '{module}' does not exist: {facts_path}")

        source_text = kb_source.read_text(encoding="utf-8")
        updated_match = re.search(r"^Last updated:\s*(.+)$", source_text, re.MULTILINE)
        updated = updated_match.group(1).strip() if updated_match else "[MISSING INFO - NEED HUMAN]"
        for doc_type in MODULE_DELIVERABLE_TYPES:
            sections = PMM_TYPES[doc_type]["sections"]
            generated = to_pmm(source_text, doc_type, updated)
            output_dir = pmm_root / "modules" / module / doc_type
            final_path = output_dir / "draft-final.md"
            final_text = additive_update(
                final_path.read_text(encoding="utf-8") if final_path.exists() else "",
                generated,
            )
            before = pmm_review(generated, sections, facts_path)
            after = pmm_review(final_text, sections, facts_path)
            archive_previous(output_dir, final_text)

            drafts_dir = output_dir / "drafts"
            drafts_dir.mkdir(parents=True, exist_ok=True)
            final_path.write_text(final_text, encoding="utf-8")
            (drafts_dir / "draft-v2.md").write_text(generated, encoding="utf-8")
            report = {
                "module": module,
                "doc_type": doc_type,
                "kb_source": kb_source.relative_to(repo_root).as_posix(),
                "facts_source": facts_source,
                "status": after["status"],
                "named_gaps": after["named_gaps"],
                "before": {"score": before["score"], "readiness": before["readiness"]},
                "after": {"score": after["score"], "readiness": after["readiness"]},
                "checks": after["checks"],
            }
            (drafts_dir / "review-report.json").write_text(
                json.dumps(report, indent=2) + "\n",
                encoding="utf-8",
            )
            generated_count += 1
    return generated_count


if __name__ == "__main__":
    print(f"Generated {generate_module_pmm()} module-level PMM drafts")
