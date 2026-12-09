---
name: terminology-brand-guard
description: Enforce Northwind App brand naming, UI action verbs, plain language, and banned marketing word rules using terms.csv.
---

# Terminology & Brand Compliance Guard

## Purpose
Eliminate legacy brand names (`AcmeCloud`), non-standard UI verbs, and subjective marketing hype across all documentation drafts.

## Mandatory Replacements (`01-samples/terms.csv`)
Apply these rules during both initial drafting and final rebranding:
- **Brand Names:** Replace `AcmeCloud` with `Northwind App`, `AcmeCloud Support Hub` with `Northwind Support Hub`, `AcmeCloud Agent Console` with `Northwind Agent Console`, `AcmeCloud Supply Chain` with `Northwind Supply Chain`, and `AcmeCloud Finance` with `Northwind Finance`.
- **UI Verbs:** Replace `login` or `log in` (verb) with `sign in`. Replace `click on` or `hit` with `select`.
- **Plain Language:** Replace `utilize` with `use`.
- **Banned Marketing Adjectives:** Remove `revolutionary`, `cutting-edge`, `blazing-fast`, `seamless`, and `effortless`. Replace vague speed claims with verified metrics from `product-facts.md` (e.g., `within 2 seconds`).
- **Placeholders:** Replace any author `[TODO]` notes with `[MISSING INFO - NEED HUMAN]`.

## Verification Step
After applying replacements, run `check_terminology(draft_path)` via the `northwind-validator` MCP server and confirm `"violation_count": 0`.
