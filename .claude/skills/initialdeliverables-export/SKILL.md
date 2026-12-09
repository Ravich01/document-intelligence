---
name: initialdeliverables-export
description: Export approved KB and PMM drafts from 02-draftbase/ to PDF and HTML in 03-initialdeliverables/. Use when the user asks to build or refresh initial deliverables.
---

# Export initial deliverables

Use this workflow to export reviewed drafts. The exporter enforces the human-approval markers; do not add approval markers or bypass the gate on the user's behalf.

## Approval requirements

- Each KB `draft-final.md` and its matching `draft-final.dita` must contain `<!-- approved=true -->`.
- Each PMM `draft-final.md` must contain `<!-- approved=true -->`.
- Newly generated module-level PMM drafts under `02-draftbase/PMM/modules/` are unapproved until a human reviews and approves each file.
- Review the PMM report for `NEEDS_HUMAN_EDIT` status and `[MISSING INFO - NEED HUMAN]` gaps before approving. The exporter checks approval markers, not review status.

## Export

From the repository root, run:

```bash
python src/export_initial_deliverables.py
```

The PMM deliverable set is:

1. Positioning + Messaging House
2. Buyer's Guide (the PoC output)
3. Sales One-Pager / Datasheet
4. Battlecard
5. Launch (Solutions) Brief

The script exports approved KB drafts and approved PMM drafts. It keeps the five aggregate PMM deliverables and supports the same five for each of General, Customer Support, Supply Chain, Retail, Finance, and Admin. It writes PDF and HTML files under `03-initialdeliverables/` and updates the sample-to-draftbase and draftbase-to-initialdeliverables registries.

## Verify

- Review the command output for `SKIP` entries. They identify drafts that are missing approval or have an unsupported PMM type.
- Check the expected module folder under `03-initialdeliverables/KB/` or `03-initialdeliverables/PMM/`.
- Confirm the HTML and PDF files exist and the registry entries point to those files.
- The exporter does not delete existing deliverables when a draft is skipped. Do not treat a skipped draft as a successful export.
