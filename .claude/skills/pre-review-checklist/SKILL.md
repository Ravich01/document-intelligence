---
name: pre-review-checklist
description: Audit a documentation draft for style, completeness, terminology, and source traceability without rewriting the draft.
---

# Automated Pre-Review Checklist

## Role Constraint
You are an evaluator, not an author. Do **not** rewrite `draft-v1.md`. Output a structured JSON report (`outputs/review-report.json`) combining deterministic MCP tool results with editorial checks.

## Evaluation Workflow
1. Call `validate_draft(draft_path="outputs/draft-v1.md")` on the `northwind-validator` MCP server.
2. Inspect the draft against all 7 readiness gates:
   - **Gate 1 (Title):** Starts with a single `# ` H1 task title.
   - **Gate 2 (Prerequisites):** Explicitly states required licenses, roles, or file limits before step 1.
   - **Gate 3 (Numbered Steps):** Procedure uses numbered steps (`1.`, `2.`) with imperative verbs.
   - **Gate 4 (Traceability):** Every numeric threshold, error code, role ID, and template code cites a valid `[KB-XX]` chunk and matches `product-facts.md`.
   - **Gate 5 (Terminology):** Zero matches against `deprecated_term` in `01-samples/terms.csv`.
   - **Gate 6 (No Unresolved Tags):** Zero `[TODO]` or `[MISSING INFO - NEED HUMAN]` tags remain unresolved.
   - **Gate 7 (Readability):** No prose block exceeds 4 lines; passive voice is kept below 20%.

## Readiness Classification
- **Ready (`90–100`):** Zero terminology violations, zero unresolved placeholders, and 100% claim traceability.
- **Needs Minor Fix (`70–89`):** Structural framework is sound, but terminology, prerequisite ordering, or minor prose defects require automated cleanup.
- **Needs Major Rewrite (`< 70`):** Missing core sections, unverified claims, or severe source gaps requiring human SME intervention.
