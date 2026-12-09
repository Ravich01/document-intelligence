# Document Intelligence Capstone: Northwind App

Turns messy source material into a reviewed, rebranded Markdown draft and a DITA-XML topic. Every step is grounded in a local knowledge base, scored by deterministic rules, and held for human approval.

## Layout
```
charter.md                    Project charter and architecture
01-samples/
  release-notes/              Product team: release-notes HTML (consolidcomplete, consolidreview, consoliddraft, consolismefeedback)
  engineering-transcripts/    Engineering team: demo transcripts
  pmm-scripts/                Product marketing team: PMM scripts (empty for now; pmm-transcripts.txt is still at 01-samples/ root)
  knowledge-base/             KB reference: product-facts.md, product-access.md, style-guide.md,
                              terminology.csv, terms.csv
  *.md, *.txt                 Wiki pages and other inputs awaiting a team folder
02-draftbase/
  KB/<sample>/                KB output per input: draft-final.md, draft-final.dita, drafts/
  PMM/<sample>/               PMM output per input: draft-final.md, drafts/
  PMM/01..05 *.md             PMM suite from the release notes: positioning, buyers guide,
                              datasheet, battlecard, launch brief
  PMM/modules/<module>/<type>/ Five module-specific PMM drafts for each canonical KB module
  PMM/review-report.json      Pre-review for the PMM suite
  run-summary.json            Summary of the last demo run
rag/                          Local keyword RAG (ingest + retriever)
mcp-server/                   Custom Validator MCP server and deterministic checks
src/
  release_notes.py            Release-notes module: parse HTML, sync product facts, build KB and PMM suite
  run_demo.py                 Hand-authored demo runs for the earlier inputs
  run_pipeline.py             Live pipeline (Claude agents, needs ANTHROPIC_API_KEY)
  pmm_transform.py            KB topic to PMM deliverable transform
  dita.py                     Markdown topic to DITA topic converter
  outputs.py                  Keeps superseded versions under drafts/previous/
  refresh_outputs.py          Rebuilds 02-draftbase/ (release notes and demo inputs)
  run_live.py                 Runs the live pipeline on the Confluence inputs into 02-draftbase/KB/
expected-outputs/             Reference snapshots of the demo outputs
.claude/agents/               Drafter, Pre-Reviewer, Converter, Grammar and Spelling agents
.claude/skills/               doc-drafting-style, terminology-brand-guard, pre-review-checklist, dita-converter
tests/                        Offline tests
```

## Inputs and modules

| Team | Input | Feeds |
|---|---|---|
| Product | `01-samples/release-notes/consolidcomplete.html` (released) | KB topic, product facts, PMM suite |
| Product | `consolidreview.html`, `consoliddraft.html`, `consolismefeedback.html` (not released) | PMM launch brief, "Not yet released" section only |
| Engineering | `01-samples/engineering-transcripts/*.txt` | KB topic per transcript |
| Product marketing | `01-samples/pmm-scripts/*` (currently `01-samples/pmm-transcripts.txt`) | PMM document per script |

Release-notes status comes from the file name. Only released items are verified product facts. Items in review, draft, or SME feedback appear only under "Not yet released" in the launch brief, and they are marked not for publication.

## Stages for every input

1. **Rapid first draft.** Keep the raw source as `drafts/draft-v1.md`, then write a grounded draft that cites `[KB-NN]` facts.
2. **Automated pre-review.** Score structure, terminology, placeholders, claim traceability, and open gaps deterministically. Open gaps stay visible as `[MISSING INFO - NEED HUMAN]`.
3. **Convert, rebrand, and clean up.** Apply rebranding and deduplication, produce the final Markdown, and convert KB topics to DITA-XML. A cross-document terminology check covers every final file.

Status is `PENDING_HUMAN_APPROVAL` only when no gaps remain. Otherwise it is `NEEDS_HUMAN_EDIT` with the gaps named. Human review remains required; nothing publishes automatically.

## Output rules

- Each output folder is named after its input file's stem. For example, `02-draftbase/KB/consolidcomplete/`.
- KB folder: `draft-final.md` and `draft-final.dita` at the top level. `drafts/` holds `draft-v1.md`, `draft-v2.md` (the latest grounded draft), and `review-report.json`.
- PMM folder: `draft-final.md` at the top level, and `drafts/` with the same kinds of files.
- `PMM/modules/<module>/<type>/` contains five grounded PMM drafts for each of General, Customer Support, Supply Chain, Retail, Finance, and Admin. These are generated from each module's KB draft and facts source; unsupported details remain marked `[MISSING INFO - NEED HUMAN]`.
- **Previous versions:** when an input changes, the superseded finals and drafts move to `drafts/previous/<timestamp>/` before the new ones are written. Unchanged inputs leave no archive.
- The release-notes module writes its aggregate PMM suite at `02-draftbase/PMM/`. The module-specific set supplements, and does not replace, those five aggregate documents.

## Refresh

```bash
python src/refresh_outputs.py
```

A Claude Code `PostToolUse` hook in `.claude/settings.json` runs `python src/refresh_outputs.py` after file edits. The script fingerprints `01-samples/` and rebuilds only when it changed. It rebuilds both the release-notes outputs and the demo inputs. Edits made outside Claude need `python src/refresh_outputs.py`.

Caution: the offline rebuild replaces the live pipeline's drafts for the same input names. Previous versions are kept under `drafts/previous/`, but run the live pipeline again if you want its drafts to be current.

## Setup
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY=your-key
```

## Build the knowledge index
```bash
python rag/ingest.py
python rag/retriever.py "sign in to Northwind App"
```

## Update draftbase from samples (no API key)
```bash
python src/refresh_outputs.py          # Refresh draftbase from local samples
python src/refresh_outputs.py --force  # Force a complete rebuild
```
The first command rebuilds the release-notes outputs (KB topic, PMM suite, product facts) and every demo input. Inputs whose files are missing are skipped and listed under `skipped_inputs` in `02-draftbase/run-summary.json`.

Use `python src/refresh_outputs.py` to refresh `02-draftbase/` only when local files in `01-samples/` have changed. Use `python src/refresh_outputs.py --force` to rebuild all KB and PMM outputs regardless of the last refresh state.

Refreshes preserve existing Markdown in `02-draftbase/` and add new entries from `01-samples/`; they do not automatically remove old content. To keep an old entry but prevent it from being re-added as active content, wrap it in an HTML comment (`<!-- ... -->`) in the generated Markdown. Superseded snapshots are also kept under `drafts/previous/`.

## Generate initial PDF and HTML deliverables
```bash
python src/export_initial_deliverables.py
```
This command exports approved KB `draft-final.md` files from `02-draftbase/KB/` into `03-initialdeliverables/KB/<module>/`. For each KB article, add `<!-- approved=true -->` at the end of both `draft-final.md` and `draft-final.dita`. Both files must have the marker. PMM exports include the five aggregate deliverables—Positioning + Messaging House, Buyer’s Guide, Sales One-Pager / Datasheet, Competitive Battlecard, and Launch Solutions Brief—plus five module-specific drafts for each of the six modules. Add `<!-- approved=true -->` at the end of each PMM `.md` file to approve it; newly generated module drafts are unapproved by default. Unapproved files are skipped, and existing deliverables are left untouched. New generated content clears an existing approval marker; re-approve after reviewing. Remove the marker when making manual edits, then add it again after approval. The command writes PDF and HTML files and maintains `01-samples/draftbase-entry.json` for sample-to-draftbase history and `02-draftbase/initialdeliverables-entry.json` for draftbase-to-initialdeliverables history.

## Run the live pipeline on the Confluence inputs (needs ANTHROPIC_API_KEY)
```bash
python src/run_live.py
```
This runs the Claude agents on the five Confluence inputs and arranges each result into `02-draftbase/KB/<name>/` with the layout above. It takes several minutes and uses API tokens. It does not build PMM documents. For a single input, `python src/run_pipeline.py --source <file> --query "<query>" --out <folder>` writes a flat folder and does not use the `02-draftbase/` layout.

## Fetch Confluence folder inputs (needs ATLASSIAN_EMAIL and ATLASSIAN_API_TOKEN)
```bash
python src/confluence_fetch.py --url "https://ravi-chandran-iyer.atlassian.net/wiki/spaces/ProductInp/folder/163881" --refresh
```
This command fetches module pages from the Confluence folder, routes them to the matching team folders under `01-samples/`, and rebuilds `02-draftbase/`. The `--refresh` option runs `python src/refresh_outputs.py --force` after the fetched inputs are saved.

## Update samples, draftbase, and initialdeliverables
Run these commands from the repository root:
```bash
python src/confluence_fetch.py --url "https://ravi-chandran-iyer.atlassian.net/wiki/spaces/ProductInp/folder/163881" --refresh
python src/refresh_outputs.py
python src/export_initial_deliverables.py
```
The first command fetches Confluence inputs into `01-samples/` and refreshes `02-draftbase/`. Use the second after adding or editing sample files locally. The third generates PDF and HTML files in `03-initialdeliverables/` from approved drafts only. KB articles need `<!-- approved=true -->` in both `draft-final.md` and `draft-final.dita`; PMM deliverables need it in their final `.md` file.

## Run the offline demo (no API key needed)
```bash
python src/run_demo.py
```
This runs the hand-authored sections for the earlier inputs. Inputs whose files are no longer in `01-samples/` are skipped and listed under `skipped_inputs` in the summary.

## Run the offline tests (no API key needed)
```bash
python -m pytest tests -q
```

## Review grammar and spelling
Run the `grammar-and-spelling` agent to review prose in `01-samples/`, `02-draftbase/`, and `03-initialdeliverables/`. It writes a JSON report in each folder, with each confirmed error recorded as an entry containing the original wording, suggested correction, file, and line. The Confluence fetch and release-notes refresh record discovered sample inputs in `01-samples/grammar-spelling-report.json`. After the agent adds findings there, rerun `python src/refresh_outputs.py` to carry sample findings into `02-draftbase/grammar-spelling-report.json`; `python src/export_initial_deliverables.py` carries draftbase findings into `03-initialdeliverables/grammar-spelling-report.json`. Findings are propagated with original file provenance and are not duplicated. The CLI commands track and propagate findings; run the agent to detect errors.

## Use the validator as an MCP server
The root `.mcp.json` registers the server with Claude Code:
```json
{ "mcpServers": { "northwind-validator": { "command": "python", "args": ["mcp-server/validate_server.py"] } } }
```
Tools: `validate_draft(draft_path)`, `validate_dita(dita_path)`, `check_terminology(text_path)`.

## Notes
- Retrieval is keyword BM25 for this PoC. Swap in embeddings by changing `rag/ingest.py` and `rag/retriever.py`.
- Terminology comes from `01-samples/knowledge-base/terms.csv` and `01-samples/knowledge-base/terminology.csv`, read together.
- Samples are synthetic. Do not add real customer or internal content.
