---
name: doc-drafting-style
description: Structure, tone, and formatting rules for Northwind App documentation drafts. Use whenever writing or revising a product topic, how-to, or procedure, including first drafts from transcripts, wiki pages, or marketing copy, even when the user does not ask for a specific format.
---

# Doc drafting style

## Required structure
Write each topic in this order:

1. `# Title`: a short task name, such as "Sign in to the Northwind App."
2. `Version:` and `Last updated:` lines with a date in YYYY-MM-DD format.
3. `## Overview`: one or two sentences on what the reader will accomplish.
4. `## Prerequisites`: bullet list of what the reader needs before starting.
5. `## Steps`: a numbered list. One action per step. Start each step with a verb.
6. `## Example`: one concrete walkthrough of the steps with real values.
7. `## Troubleshooting`: known limits and what to do when they apply.

## Tone
- Neutral voice. Address the reader as "you."
- Short sentences, under 20 words where possible.
- Active voice. Say who acts.
- Present tense. Keep every prose paragraph to 4 lines or fewer.
- No marketing words. Never use "revolutionary," "cutting-edge," "game-changing," or "seamless."

## Citations
- Every numbered step ends with a chunk citation in the form `[C:product-facts#2]`.
- If the chunks do not support a step, write `[MISSING INFO - NEED HUMAN]` in place of the step. Never guess.
- Do not cite chunks for the Overview or Title.
- Before drafting, call `search_product_facts` on the `northwind-doc-validator` MCP server to retrieve the matching chunks. The `[C:…]` format stays, because the validator checks it.

## Content rules
- Use only facts from the retrieved chunks.
- Drop timestamps, speaker labels, filler ("um," "uh," "you know"), and asides.
- Drop marketing claims unless a chunk states the same fact.
- Keep numbers exactly as written in the source chunks.

## Example of a good step
`3. Select Sign in. [C:product-facts#2]`

## Example of a bad step
`3. Sign in smoothly with our seamless login experience.` (marketing tone, no citation, uses a banned word and a retired term)
