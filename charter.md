# Project Charter: Document Intelligence Platform (Northwind App)

## Problem
Teams produce product documentation from messy sources: demo-recording transcripts, wiki pages, and marketing blurbs. First drafts are slow, inconsistent in style, sometimes invent steps, and use retired or off-brand terms. Reviewers spend most of their time on mechanical checks.

## Scope (one flow, depth over breadth)
Source material -> First draft (grounded by RAG) -> Automated pre-review -> Revised draft -> Rebrand, cleanup, and DITA-XML conversion -> Human approval.

Out of scope for this capstone: production vector databases, live YouTube ingestion, n8n deployment, real company content, and multi-tenant hosting.

## Architecture
Three Claude agents, sequenced by a deterministic Python orchestrator:

| Agent | Model | Job | Output |
|---|---|---|---|
| Drafter | Sonnet | Ingests raw source, writes the first draft and revisions using only retrieved chunks | `draft-vN.md` |
| Pre-Reviewer | Sonnet | Judges what rules cannot (step support, logical order, completeness). Scores nothing and never rewrites | `review` JSON |
| Converter | Haiku | Converts branded Markdown to DITA topic XML | `draft-final.dita` |

The orchestrator (`src/run_pipeline.py`) is code, not an agent. It owns the loop, the rebrand and cleanup transforms, and the stop rules.

Deterministic tooling supplies the numbers. The Custom Validator MCP server (`mcp-server/validate_server.py`) returns a rule-based score and readiness. Model judgment never sets the score.

## Tools and data
- Validator MCP: `validate_draft`, `validate_dita`, `check_terminology`.
- Local RAG: keyword BM25 index over `samples/knowledge-base/*.md`, top 3 chunks, no cloud services.
- GitHub: source of truth. Pipeline output is committed to a branch and opened as a pull request.

## Success criteria
1. Sample 1 (transcript) and Sample 2 (wiki plus marketing) each produce a draft that scores at least 90 on the validator, or a clear `NEEDS_HUMAN_EDIT` status with named gaps.
2. Zero steps without a chunk citation. Unsupported steps appear as `[MISSING INFO - NEED HUMAN]`, never as invented content.
3. Zero banned terms and zero retired terms in the final output.
4. DITA output is well-formed XML with a `topic` root and a `title`.
5. Demo shows before and after scores (draft-v1 vs final).

## Human-in-the-loop
Pipeline status is always `PENDING_HUMAN_APPROVAL` or `NEEDS_HUMAN_EDIT`. Nothing publishes automatically. A named reviewer approves the pull request. That approval, with timestamp and reviewer name, is recorded in the validation notes.

## Data and safety
- All samples are synthetic. The product is "Northwind App."
- No real internal URLs, wiki pages, recordings, logos, or customer data.
- Prompts and outputs contain only the synthetic corpus.

## Risks and mitigations
| Risk | Mitigation |
|---|---|
| Hallucinated steps | RAG grounding, citation requirement, validator traceability check |
| Model drift changes scores | Scores come from deterministic rules, not model output |
| Reviewer and drafter agree on bad content | Deterministic checks run independently of both agents |
| Over-reliance on keyword retrieval | Documented upgrade path to embeddings in the upgrade path below |

Upgrade path: replace the BM25 index in `rag/ingest.py` and `rag/retriever.py` with embeddings (for example `text-embedding-3-small` or Voyage) and keep the citation format unchanged.

## Deliverables
- Repository with README, charter, skills, agents, MCP server, RAG, orchestrator, samples, and tests.
- Three-slide deck and a 2-minute demo video (not included in this starter pack).
- Validation notes with the approval record.
