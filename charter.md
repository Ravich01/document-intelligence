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
- Local RAG: keyword BM25 index over `01-samples/knowledge-base/*.md`, top 3 chunks, no cloud services.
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

## Pipeline charter (added)

### 1. Problem Statement
Technical writers and product teams spend excessive manual effort converting unstructured demo recording transcripts, outdated wiki dumps, and hype-heavy marketing blurbs into publication-ready documentation. Manual cleanup introduces inconsistent product terminology (legacy brand names), missing prerequisites, unverified technical claims, and formatting bottlenecks across Markdown and DITA-XML outputs.

### 2. Target Users
- **Technical Writers & Information Architects:** Generate structured first drafts from raw SME inputs and enforce brand/style compliance before peer review.
- **Documentation Reviewers & Content Leads:** Receive deterministic pre-review readiness scores and source-traceability checks prior to human approval.

### 3. Input Sources
- **Unstructured Demo Transcripts:** Raw spoken walkthroughs containing timestamps, speaker labels, and conversational filler (e.g., `01-samples/sample-2-supply-chain-transcript.txt`).
- **Legacy Wiki Pages & Marketing Blurbs:** Outdated internal notes and promotional copy containing deprecated branding (`AcmeCloud`), passive voice, and unresolved `[TODO]` tags (e.g., `01-samples/sample-1-customer-support-wiki.md`).
- **Verified Knowledge Base (Local RAG Ground Truth):** `01-samples/knowledge-base/product-facts.md` and `01-samples/terms.csv`.

### 4. Expected Output
- **Structured First Draft (`outputs/draft-v1.md`):** Task-based Markdown topic grounded in `[KB-XX]` source facts.
- **Deterministic Pre-Review Report (`outputs/review-report.json`):** 0–100 readiness score, terminology violation log, and claim-traceability check generated by the local MCP validator.
- **Rebranded & Cleaned Final Output (`outputs/draft-final.md` and optional `outputs/draft-final.dita`):** Publication-ready topic with deprecated terms replaced, prose tightened, and well-formed XML verified.

### 5. Scope & Exclusions
- **In Scope:** Single end-to-end flow (*Source Material $\rightarrow$ RAG-Grounded First Draft $\rightarrow$ Automated Pre-Review $\rightarrow$ Rebranded/Cleaned Output + Validation Summary*) demonstrated across two realistic synthetic inputs.
- **Exclusions:**
  - Full-scale enterprise CMS publishing or multi-repo translation pipelines.
  - Real customer data, internal company URLs, or proprietary product names (all samples use synthetic "Northwind App" data).
  - Unsupervised auto-publishing (human review and approval remain mandatory before merging any pull request).

### 6. Success Criteria
1. **End-to-End Execution:** Pipeline processes at least two distinct sample types (wiki dump and demo transcript) without manual intervention between draft, review, and cleanup stages.
2. **Measurable Quality Lift:** Deterministic validator score improves from initial draft (`< 85`) to final rebranded draft (`>= 90`) with zero deprecated `AcmeCloud` or banned marketing terms remaining.
3. **Zero Hallucinated Metrics:** 100% of numeric limits, UI paths, role names, and template codes in the final output trace back to a verified `[KB-XX]` chunk in `product-facts.md`.
4. **Reproducibility:** Any reviewer can clone the repository, run `mcp-server/validator.py`, and reproduce the demo locally.

## PMM use case (added)

Product marketing deliverables fall into five groups: strategy, launch, sales enablement, customer-facing, and internal. This pipeline fits the procedure-shaped ones best. Its drafting template (Overview, Prerequisites, Steps, Example, Troubleshooting) suits how-to topics and release notes. It does not suit positioning documents or battlecards, which need their own templates.

| Capstone input | Pipeline output | Fit |
|---|---|---|
| Demo transcript | How-to topic (`draft-v1.md`), then user guide or help article | Good: the drafting skill was built for this |
| Wiki page (internal features) | External release notes; internal launch brief | Good for release notes. A launch brief needs its own template. |
| Marketing blurb | Rebranded text checked against the terms file | Partial: the rules catch banned words, but the output is not a datasheet or FAQ |
| All three combined | Pre-review report: terminology, claim traceability, readiness score | Good: this is what the validator does |

**Gaps:**
- No template for positioning docs, messaging houses, or battlecards.
- The claim check only verifies facts against `product-facts.md`. It cannot judge whether messaging is consistent across documents.

**Five deliverables for the 3-slide deck, limited to what the pipeline can produce:**
1. Release notes (PoC output): fits.
2. User guide topic from the demo transcript: fits.
3. Internal launch brief from the wiki: needs a new template.
4. Battlecard: needs a new template and a competitor facts file.
5. Sales one-pager: partial; needs a datasheet template.
