# Document Intelligence Capstone: Northwind App

Turns messy source material into a reviewed, rebranded Markdown draft and a DITA-XML topic. Every step is grounded in a local knowledge base, scored by deterministic rules, and held for human approval.

## Layout
```
charter.md                  Project charter and architecture
samples/                    Source inputs, terminology, and knowledge base
rag/                        Local keyword RAG (ingest + retriever)
mcp-server/                 Custom Validator MCP server (Python)
.claude/agents/             Drafter, Pre-Reviewer, Converter agent definitions
.claude/skills/             doc-drafting-style, terminology-brand-guard,
                            pre-review-checklist, dita-converter
src/                        Orchestrator and transforms
tests/                      Offline tests for validator and DITA checks
expected-outputs/           Reference outputs for the demo
outputs/KB/<sample>/        KB output per input: draft-final.md, draft-final.dita, drafts/
outputs/PMM/<sample>/       PMM output per input: draft-final.md, drafts/
outputs/                    hand-written PMM materials, run-summary.json
src/pmm_transform.py        KB topic to PMM deliverable transform
src/refresh_outputs.py      Rebuilds outputs when anything in samples/ changes
```

## Input-to-output flow

Keep source material in `samples/`, including demo recordings, wiki pages, and marketing content, plus the knowledge base in `samples/knowledge-base/`. Every input goes through the same three stages:

1. **Rapid first draft.** Keep the raw source as `draft-v1.md`, then write a grounded draft that cites `[KB-NN]` facts.
2. **Automated pre-review.** Score style, completeness, terminology, claims, and readiness deterministically. Open gaps stay visible as `[MISSING INFO - NEED HUMAN]`.
3. **Convert, rebrand, and clean up.** Apply rebranding and deduplication, then produce the final Markdown. KB topics also become DITA-XML, and a cross-document terminology check covers every final file.

Each input yields two output types:

Each output folder is named after its input file's stem, for example `outputs/KB/general-kb-inputs/`.

- **KB** (`outputs/KB/<sample>/`): `draft-final.md` and `draft-final.dita` at the top level. The `drafts/` subfolder holds `draft-v1.md` (the raw source), `draft-v2.md` (the latest grounded draft), and `review-report.json`.
- **PMM** (`outputs/PMM/<sample>/`): one marketing deliverable per input, transformed from the same grounded KB draft. Wiki inputs become launch briefs, transcripts become sales one-pagers, and marketing copy becomes a datasheet. `draft-final.md` is at the top level, and `drafts/` holds `draft-v1.md`, `draft-v2.md`, and `review-report.json`. Status is `PENDING_HUMAN_APPROVAL` only when no gaps remain. Otherwise it is `NEEDS_HUMAN_EDIT` with the gaps named.
- **Previous versions:** when an input changes, the superseded finals and drafts move to `drafts/previous/<timestamp>/` before the new ones are written. Unchanged inputs leave no archive.

Outputs refresh automatically. A Claude Code `PostToolUse` hook in `.claude/settings.json` runs `src/refresh_outputs.py` after edits. The script fingerprints `samples/` and rebuilds only when it changed. Edits made outside Claude need `python src/refresh_outputs.py`.

Human review remains required; the pipeline does not publish content. Hand-written PMM deliverables, such as the GTM plan and the case study, stay at the top of `outputs/PMM/`.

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

## Run the pipeline
```bash
python src/run_pipeline.py --source samples/sample-1-transcript.txt \
  --query "sign in and export a project in Northwind App" --out outputs/KB/sample-1

python src/run_pipeline.py --source samples/sample-2-wiki.md \
  --query "sign in and export a project in Northwind App" --out outputs/KB/sample-2
```
Each run writes `draft-v*.md`, `draft-final-branded.md`, `draft-final.dita`, and `review-report.json`. The status field is `PENDING_HUMAN_APPROVAL` or `NEEDS_HUMAN_EDIT`.

Run the deterministic build over all inputs with `python src/run_demo.py`, or `python src/refresh_outputs.py` to rebuild only when `samples/` changed. It writes KB outputs to `outputs/KB/<sample>/`, PMM outputs to `outputs/PMM/<sample>/`, a summary to `outputs/run-summary.json`, and snapshots to `expected-outputs/`. It needs no API key.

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
- Samples are synthetic. Do not add real customer or internal content.
