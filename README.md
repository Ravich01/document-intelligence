# Document Intelligence Capstone: Northwind App

Turns messy source material into a reviewed, rebranded Markdown draft and a DITA-XML topic. Every step is grounded in a local knowledge base, scored by deterministic rules, and held for human approval.

## Layout
```
charter.md                    Project charter and architecture
samples/
  release-notes/              Product team: release-notes HTML (consolidcomplete, consolidreview, consoliddraft, consolismefeedback)
  engineering-transcripts/    Engineering team: demo transcripts
  pmm-scripts/                Product marketing team: PMM scripts (empty for now; pmm-transcripts.txt is still at samples/ root)
  knowledge-base/             KB reference: product-facts.md, product-access.md, style-guide.md,
                              terminology.csv, terms.csv
  *.md, *.txt                 Wiki pages and other inputs awaiting a team folder
draftbase/
  KB/<sample>/                KB output per input: draft-final.md, draft-final.dita, drafts/
  PMM/<sample>/               PMM output per input: draft-final.md, drafts/
  PMM/01..05 *.md             PMM suite from the release notes: positioning, buyers guide,
                              datasheet, battlecard, launch brief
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
  refresh_outputs.py          Rebuilds draftbase/ (release notes and demo inputs)
  run_live.py                 Runs the live pipeline on the Confluence inputs into draftbase/KB/
expected-outputs/             Reference snapshots of the demo outputs
.claude/agents/               Drafter, Pre-Reviewer, Converter agent definitions
.claude/skills/               doc-drafting-style, terminology-brand-guard, pre-review-checklist, dita-converter
tests/                        Offline tests
```

## Inputs and modules

| Team | Input | Feeds |
|---|---|---|
| Product | `samples/release-notes/consolidcomplete.html` (released) | KB topic, product facts, PMM suite |
| Product | `consolidreview.html`, `consoliddraft.html`, `consolismefeedback.html` (not released) | PMM launch brief, "Not yet released" section only |
| Engineering | `samples/engineering-transcripts/*.txt` | KB topic per transcript |
| Product marketing | `samples/pmm-scripts/*` (currently `samples/pmm-transcripts.txt`) | PMM document per script |

Release-notes status comes from the file name. Only released items are verified product facts. Items in review, draft, or SME feedback appear only under "Not yet released" in the launch brief, and they are marked not for publication.

## Stages for every input

1. **Rapid first draft.** Keep the raw source as `drafts/draft-v1.md`, then write a grounded draft that cites `[KB-NN]` facts.
2. **Automated pre-review.** Score structure, terminology, placeholders, claim traceability, and open gaps deterministically. Open gaps stay visible as `[MISSING INFO - NEED HUMAN]`.
3. **Convert, rebrand, and clean up.** Apply rebranding and deduplication, produce the final Markdown, and convert KB topics to DITA-XML. A cross-document terminology check covers every final file.

Status is `PENDING_HUMAN_APPROVAL` only when no gaps remain. Otherwise it is `NEEDS_HUMAN_EDIT` with the gaps named. Human review remains required; nothing publishes automatically.

## Output rules

- Each output folder is named after its input file's stem. For example, `draftbase/KB/consolidcomplete/`.
- KB folder: `draft-final.md` and `draft-final.dita` at the top level. `drafts/` holds `draft-v1.md`, `draft-v2.md` (the latest grounded draft), and `review-report.json`.
- PMM folder: `draft-final.md` at the top level, and `drafts/` with the same kinds of files.
- **Previous versions:** when an input changes, the superseded finals and drafts move to `drafts/previous/<timestamp>/` before the new ones are written. Unchanged inputs leave no archive.
- The release-notes module writes its PMM suite at `draftbase/PMM/` (not per input), because the five documents cover the whole release.

## Refresh

A Claude Code `PostToolUse` hook in `.claude/settings.json` runs `python src/refresh_outputs.py` after file edits. The script fingerprints `samples/` and rebuilds only when it changed. It rebuilds both the release-notes outputs and the demo inputs. Edits made outside Claude need `python src/refresh_outputs.py`.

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
python src/refresh_outputs.py --force  # rebuild all of draftbase/ from samples/
python src/refresh_outputs.py          # rebuild only if samples/ changed since the last run
```
The first command rebuilds the release-notes outputs (KB topic, PMM suite, product facts) and every demo input. Inputs whose files are missing are skipped and listed under `skipped_inputs` in `draftbase/run-summary.json`.

## Run the live pipeline on the Confluence inputs (needs ANTHROPIC_API_KEY)
```bash
python src/run_live.py
```
This runs the Claude agents on the five Confluence inputs and arranges each result into `draftbase/KB/<name>/` with the layout above. It takes several minutes and uses API tokens. It does not build PMM documents. For a single input, `python src/run_pipeline.py --source <file> --query "<query>" --out <folder>` writes a flat folder and does not use the `draftbase/` layout.

## Run the offline demo (no API key needed)
```bash
python src/run_demo.py
```
This runs the hand-authored sections for the earlier inputs. Inputs whose files are no longer in `samples/` are skipped and listed under `skipped_inputs` in the summary.

## Run the offline tests (no API key needed)
```bash
python -m pytest tests -q
```

## Use the validator as an MCP server
The root `.mcp.json` registers the server with Claude Code:
```json
{ "mcpServers": { "northwind-validator": { "command": "python", "args": ["mcp-server/validate_server.py"] } } }
```
Tools: `validate_draft(draft_path)`, `validate_dita(dita_path)`, `check_terminology(text_path)`.

## Notes
- Retrieval is keyword BM25 for this PoC. Swap in embeddings by changing `rag/ingest.py` and `rag/retriever.py`.
- Terminology comes from `samples/knowledge-base/terms.csv` and `samples/knowledge-base/terminology.csv`, read together.
- Samples are synthetic. Do not add real customer or internal content.
