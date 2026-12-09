---
name: cleanup-and-convert
description: Resolve pre-review defects, tighten prose, rebrand terms, and convert clean Markdown into well-formed DITA-XML.
---

# Document Cleanup, Rebranding & DITA Conversion

## Purpose
Take `draft-v1.md` and `review-report.json`, resolve every flagged defect using only verified facts from the source input and `product-facts.md`, and produce clean deliverables.

## Cleanup Rules
1. **Fix Pre-Review Defects:** Move misplaced prerequisites (such as license or permission requirements) out of step notes and into `## Prerequisites`.
2. **De-Duplicate & Tighten:** Remove repeated sentences, conversational filler (`um`, `basically`, `pretty much`), and paragraphs longer than 4 lines.
3. **Convert Passive to Active:** Rewrite passive constructions (e.g., `"the ticket status is changed to Escalated by the system"`) into active voice (`"The system changes the ticket status to Escalated"`).
4. **Rebrand:** Apply all rules from `terminology-brand-guard` so `check_terminology` passes with 0 violations.

## DITA-XML Mapping Rules (`outputs/draft-final.dita`)
When generating DITA task output, map Markdown elements cleanly and ensure valid XML syntax:
- Wrap the document in `<?xml version="1.0" encoding="UTF-8"?>` and `<task id="northwind-task">...</task>`.
- `# Title` $\rightarrow$ `<title>Title</title>`
- `## Overview` $\rightarrow$ `<shortdesc>...</shortdesc>`
- `## Prerequisites` $\rightarrow$ `<taskbody><prereq>...</prereq>`
- `## Procedure` (`1.`, `2.`) $\rightarrow$ `<steps><step><cmd>...</cmd></step></steps>`
- Inline code (`` `ESC-99` ``) $\rightarrow$ `<codeph>ESC-99</codeph>`
- Strip `[KB-XX]` citation tags from final customer-facing `.md` and `.dita` outputs after validation passes.

## Final Gate
Run `validate_draft(draft_path="outputs/draft-final.md", dita_path="outputs/draft-final.dita")` to confirm `"readiness": "Ready"` and `"dita_xml": {"pass": true}` before requesting human PR approval.
