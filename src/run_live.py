#!/usr/bin/env python3
"""Run the live Claude pipeline (src/run_pipeline.py) on the Confluence inputs and arrange the output
into the 02-draftbase/ layout:

  02-draftbase/KB/draft-kb-<module>/draft-<name>/draft-final.md, draft-final.dita
  02-draftbase/KB/draft-kb-<module>/draft-<name>/drafts/draft-v*.md, review-report.json

Needs ANTHROPIC_API_KEY in the environment. Each input takes a few minutes and costs API tokens.
"""
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "src"))
sys.path.insert(0, str(REPO / "mcp-server"))

import run_pipeline  # noqa: E402
from feed_layout import find_input, kb_draft_dir  # noqa: E402
from outputs import archive_previous  # noqa: E402

KB_OUT = REPO / "02-draftbase" / "KB"
STAGING = REPO / ".live-staging"

INPUTS = (  # (name, input file stem, query)
    ("customer-support-ticket-escalation", "customer-support-ticket-escalation",
     "escalate a Northwind Support Hub ticket to Tier 2 Engineering with an Enterprise SLA and send ESC-99"),
    ("finance-month-end-reconciliation", "finance-month-end-reconciliation",
     "month-end invoice reconciliation Finance Accounts Payable variance 2% $50 Finance_Controller audit log CSV PDF"),
    ("supply-chain-low-stock-reorder", "supply-chain-low-stock-reorder",
     "Supply Chain low stock reorder threshold Warehouse Rules bulk CSV 5 MB $10,000 Finance Manager EDI"),
    ("supply-chain-wiki", "sample-2-supply-chain-wiki",
     "Supply Chain demand sensing forecasting multi-vendor split routing spend cap ERP API sync Warehouse Rules $10,000 Finance Manager"),
    ("admin-sso-configuration", "admin-sso-configuration",
     "Admin Center SAML 2.0 single sign-on Organization Owner metadata URL role mapping Support_Agent Finance_Controller"),
    ("retail-pos-sync-marketing", "retail-pos-sync-marketing",
     "Retail POS Sync barcode scan inventory 2 seconds iOS 16 Android 13 curbside offline sync"),
)


def arrange(stage: Path, out: Path) -> None:
    """Move the pipeline's flat files into 02-draftbase/KB/<name>/ with the drafts/ layout."""
    final_md = stage / "draft-final-branded.md"
    final_text = final_md.read_text(encoding="utf-8")
    archive_previous(out, final_text)
    (out / "drafts").mkdir(parents=True, exist_ok=True)
    for path in stage.glob("draft-v*.md"):
        shutil.copy2(path, out / "drafts" / path.name)
    shutil.copy2(stage / "review-report.json", out / "drafts" / "review-report.json")
    (out / "draft-final.md").write_text(final_text, encoding="utf-8")
    shutil.copy2(stage / "draft-final.dita", out / "draft-final.dita")


def main() -> None:
    for name, stem, query in INPUTS:
        source = find_input(stem)
        if source is None:
            print(f"SKIP {name}: no 01-samples/feed-*/{stem}.* found", flush=True)
            continue
        stage = STAGING / name
        if stage.exists():
            shutil.rmtree(stage)
        print(f"=== {name}", flush=True)
        report = run_pipeline.run(source, query, stage)
        arrange(stage, kb_draft_dir(KB_OUT, name))
        print(f"=== {name}: status {report['status']}", flush=True)
    shutil.rmtree(STAGING, ignore_errors=True)


if __name__ == "__main__":
    main()
