# Document Intelligence Capstone: Northwind App

Turns messy source material into a reviewed, rebranded Markdown draft and a DITA-XML topic. Every step is grounded in a local knowledge base, scored by deterministic rules, and held for human approval.

## Layout
```
charter.md                  Project charter and architecture
samples/                    Synthetic sources and knowledge base
rag/                        Local keyword RAG (ingest + retriever)
mcp-server/                 Custom Validator MCP server (Python)
.claude/agents/             Drafter, Pre-Reviewer, Converter agent definitions
.claude/skills/             doc-drafting-style, terminology-brand-guard,
                            pre-review-checklist, dita-converter
src/                        Orchestrator and transforms
tests/                      Offline tests for validator and DITA checks
expected-outputs/           Reference outputs for the demo
outputs/                    Pipeline runs (one folder per run)
```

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
  --query "sign in and export a project in Northwind App" --out outputs/sample-1

python src/run_pipeline.py --source samples/sample-2-wiki.md \
  --query "sign in and export a project in Northwind App" --out outputs/sample-2
```
Each run writes `draft-v*.md`, `draft-final-branded.md`, `draft-final.dita`, and `review-report.json`. The status field is `PENDING_HUMAN_APPROVAL` or `NEEDS_HUMAN_EDIT`.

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
