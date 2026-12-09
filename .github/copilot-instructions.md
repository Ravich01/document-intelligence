# Copilot instructions: Northwind App documentation

This repository produces Northwind App product documentation from synthetic source material. Follow these rules when writing or reviewing drafts.

## Where the rules live
- Project scope and success criteria: `charter.md`
- Topic structure, tone, and citation format: `.claude/skills/doc-drafting-style/SKILL.md`
- Approved terms and banned words: `01-samples/terms.csv` (columns: `deprecated_term`, `approved_term`, `category`, `rule_note`)
- Verified facts: `01-samples/knowledge-base/product-facts.md`, split into chunks by `<!-- KB-NN -->` markers

## Drafting rules
- Use this heading order: `# Title`, `Version:` and `Last updated:` lines, `## Overview`, `## Prerequisites`, `## Steps`, `## Example`, `## Troubleshooting`.
- Write numbered steps. Each step starts with an imperative verb and ends with a chunk citation in the form `[C:product-facts#2]`.
- Use only facts found in `product-facts.md`. If a step is not supported, write `[MISSING INFO - NEED HUMAN]` in its place. Never guess.
- Keep numbers, limits, UI labels, role names, and template codes exactly as they appear in the chunk.
- Do not use banned words: "revolutionary," "cutting-edge," "game-changing," or "seamless."
- Use "Northwind App" and the approved terms from `01-samples/terms.csv`. Do not use retired names such as `AcmeCloud`.

## Validation
- Run the local MCP validator (`northwind-doc-validator`, from `mcp-server/validator.py`) before proposing a draft as ready.
- Tools: `validate_draft`, `check_terminology`, `verify_claims`, `search_product_facts`.
- Do not set or change a readiness score by hand. Scores come from the validator's rules.

## Tests
- Run `python -m pytest tests -q` from the repository root. The tests run offline.
