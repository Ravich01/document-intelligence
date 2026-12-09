---
name: pre-review-checklist
description: Checklist and readiness rules for reviewing Northwind App drafts before human approval. Use whenever checking a draft for completeness, style, traceability, or publish readiness, or whenever a reviewer needs to decide between ready, minor fixes, or a major rewrite.
---

# Pre-review checklist

The validator runs these checks deterministically. The Pre-Reviewer confirms the judgment items and reports findings in JSON. It does not rewrite and does not score.

## Deterministic checks (validator)
1. `title_present`: the first line is `# Title`.
2. `required_sections`: Overview, Prerequisites, Steps, Example, and Troubleshooting are present.
3. `steps_numbered`: Steps use a numbered list with no bullets.
4. `no_banned_terms`: no banned word from terminology.csv appears.
5. `no_old_terms`: no retired term from terminology.csv appears.
6. `no_placeholders`: no TODO or TBD markers.
7. `no_open_gaps`: no `[MISSING INFO - NEED HUMAN]` markers remain. A human must resolve them.
8. `version_or_date_present`: a Version or Last updated line with a date.
9. `images_have_alt_text`: every image has non-empty alt text.
10. `every_step_cited`: every numbered step carries a chunk citation.
11. `citations_resolve`: every cited chunk ID exists in the vector store.

## Judgment items (Pre-Reviewer)
- Support: each step matches what its cited chunk says.
- Order: steps follow a sequence a user can perform.
- Completeness: no missing action needed to finish the task, apart from items already marked as gaps.
- Tone: matches doc-drafting-style.

## Readiness labels
- `Ready`: all deterministic checks pass and no judgment issues are blocking.
- `Needs Minor Fix`: score 70 or higher, with one or more failing checks such as an open gap or a single uncited step.
- `Needs Major Rewrite`: score below 70.

## Reviewer output format
Return only JSON: `{"issues": [{"check": "...", "step": "...", "fix": "..."}], "notes": "..."}`. Each `fix` must be an instruction the Drafter can apply without adding facts.
