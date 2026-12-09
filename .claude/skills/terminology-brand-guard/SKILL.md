---
name: terminology-brand-guard
description: Approved product terminology and banned words for Northwind App content. Use whenever drafting, revising, rebranding, or converting Northwind App documentation, or whenever a source uses older product names, retired verbs, or marketing words that must be replaced.
---

# Terminology and brand guard

## Source of truth
`samples/knowledge-base/terminology.csv` holds all rules. Columns:
- `old`: the term to find.
- `new`: the approved replacement. Empty for banned words.
- `kind`: `term` for a replacement, `banned` for words that must not appear.

## Drafting rules
- Use the `new` form of every term. For example, write "sign in," not "login."
- Write the product name as "Northwind App" every time. Never write "AcmeCloud."
- Never write a banned word. The validator fails the draft if one appears.

## Rebranding
The orchestrator applies replacements deterministically in `src/transforms.py`, so model output does not decide them. Do not rely on the model to rebrand. Draft with the approved terms from the start so the replacement changes nothing.

## Banned words
Banned words are not auto-deleted. The draft must rewrite the sentence. Example: "Our seamless exports" becomes "Exports" with the step text unchanged.
