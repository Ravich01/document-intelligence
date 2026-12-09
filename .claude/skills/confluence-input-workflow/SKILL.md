---
name: confluence-input-workflow
description: Pull module inputs from the ProductInp Confluence folder (163881), save them into the matching 01-samples/ team folder, and regenerate KB and PMM outputs under 02-draftbase/. Use when the user asks to fetch, add, or refresh inputs from Confluence, or to regenerate draftbase from new samples.
---

# Confluence input workflow

Takes new inputs from product, engineering, and product marketing modules and produces KB and PMM outputs in `02-draftbase/`.

## Source

- Site: `ravi-chandran-iyer.atlassian.net`. Cloud ID: `ed5d6f55-7292-4ebf-bd5e-f910d4fefe95`.
- Space: `ProductInp` (ID `622596`, name `ProductInputs`).
- Folder: `163881`. Its child pages are the module inputs: Customer support, Finance Module, Supply Chain Management, Admin module, and Retail Module.
- A folder ID is not a page ID. `getConfluencePage` on `163881` returns 404. List the space's pages and keep those with `parentId` = `163881`.
- Skip the space's template and overview pages (`ProductInputs`, `Template - *`). They are not module inputs.

## Steps

1. **Authenticate.** Call `mcp__atlassian__authenticate` if the connector is not connected. Open the URL it returns. If the browser ends on an error page, call `complete_authentication` with the full callback URL.
2. **Resolve the cloud ID.** Call `getAccessibleAtlassianResources`.
3. **Resolve the space.** Call `getConfluenceSpaces` with `keys=ProductInp`.
4. **List pages.** Call `getPagesInConfluenceSpace` with `spaceId=622596` and `limit=250`. Keep pages whose `parentId` is `163881`.
5. **Save each page as plain text.** Use the page body. Remove escape backslashes (`\[`, `\]`). Keep the page's wording otherwise unchanged.
6. **Route to the team folder** (see table below). Use a lowercase, hyphenated name for the file. The output folder name is the file stem, so keep the name stable across refreshes.
7. **Register the input.** Add an alias in `CONFLUENCE_INPUTS` in `src/run_demo.py` if an existing demo section set covers the topic. Otherwise add a new `DemoSample` with a title, sections, query, and required chunks. Every numbered step needs a `[KB-NN]` citation, or `[MISSING INFO - NEED HUMAN]`.
8. **Build.** Run `python src/run_demo.py`. Inputs whose files are missing are skipped and listed under `skipped_inputs` in `02-draftbase/run-summary.json`.
9. **Verify.** Run `python -m pytest tests -q`. Check each new `02-draftbase/KB/<name>/` and `02-draftbase/PMM/<name>/` folder.
10. **Review spelling and grammar.** Run the `grammar-and-spelling` agent for `01-samples/`, `02-draftbase/`, and `03-initialdeliverables/`. It records new sample files for review in `01-samples/grammar-spelling-report.json`. After recording or updating findings, run `python src/refresh_outputs.py` to carry sample findings into the draftbase report; the exporter carries draftbase findings into the initialdeliverables report.

## Routing

| Page type | Team | Folder | Output |
|---|---|---|---|
| Transcript | Engineering | `01-samples/engineering-transcripts/` | KB folder, PMM sales one-pager |
| Marketing script or copy | Product marketing | `01-samples/pmm-scripts/` | KB folder, PMM datasheet |
| Wiki draft or notes | Product | `01-samples/wiki/` | KB folder, PMM launch brief |
| Release-notes HTML | Product | `01-samples/release-notes/` | KB topic, PMM suite (see below) |
| Facts, terms, style | KB reference | `01-samples/knowledge-base/` | Used by every run |

Current mapping:

| Confluence page | Saved as |
|---|---|
| Customer support (163843) | `01-samples/wiki/customer-support-ticket-escalation.md` |
| Finance Module (163861) | `01-samples/wiki/finance-month-end-reconciliation.md` |
| Supply Chain Management (491522) | `01-samples/engineering-transcripts/supply-chain-low-stock-reorder.txt` |
| Admin module (524307) | `01-samples/engineering-transcripts/admin-sso-configuration.txt` |
| Retail Module (65781) | `01-samples/pmm-scripts/retail-pos-sync-marketing.txt` |

## Release notes

`src/release_notes.py` reads `01-samples/release-notes/*.html`. Status comes from the file name:

- `consolidcomplete.html` is **Released**. It feeds the product facts (KB-07 to KB-11), the KB topic, and the PMM suite.
- `consolidreview.html`, `consoliddraft.html`, and `consolismefeedback.html` are **not released**. They appear only in the launch brief's "Not yet released" section, marked not for publication.

Build with `python src/refresh_outputs.py` (rebuilds when `01-samples/` changes) or `--force`.

## Output contract

KB folder `02-draftbase/KB/<name>/`:
- `draft-final.md` and `draft-final.dita` at the top level.
- `drafts/draft-v1.md` (raw source), `drafts/draft-v2.md` (latest grounded draft), `drafts/review-report.json`.
- Previous versions move to `drafts/previous/<timestamp>/` when the final changes.

PMM folder `02-draftbase/PMM/<name>/`:
- `draft-final.md` at the top level, and `drafts/` with the same kinds of files.

Status: `PENDING_HUMAN_APPROVAL` only when no gaps remain. Otherwise `NEEDS_HUMAN_EDIT`, with gaps named in the report.

## Limits

- The demo drafts reuse hand-written section sets. They are not model-drafted from the source.
- The live pipeline (`src/run_pipeline.py`) needs `ANTHROPIC_API_KEY`, and it still writes the older layout.
- Samples are synthetic. Do not add real customer or internal content.
- Do not overwrite or delete existing files in `01-samples/` root. They may belong to someone else.
