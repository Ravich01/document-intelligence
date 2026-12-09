# Day 8 Capstone Presentation (3 Slides)

## Slide 1 — PMM Problem and Project
- **Title:** Northwind Document Intelligence for PMM Launch Readiness
- **Problem:** PMM and documentation teams lose launch velocity reconciling inconsistent messaging across demos, internal wikis, and unvetted marketing drafts. This risks legacy-brand leaks and unsubstantiated product claims.
- **Target users:** Product Marketing Managers, technical writers, and launch reviewers.
- **Inputs -> Outputs:** Customer-support wiki, Supply Chain transcript, Retail marketing blurb, Finance notes, and Admin transcript -> reviewed Markdown, DITA-XML, a Retail Sales One-Pager, and deterministic readiness reports.
- **What "Good" Looks Like:** Terminology follows `samples/terms.csv`, proof points trace to verified product facts, and a human approves content before release.
- **PMM scope:** One shared transformation flow can support positioning and messaging, release notes, a Sales One-Pager, battlecards, and launch briefs. This proof of concept demonstrates five source types without building five separate generators.

*Presenter rule: Keep Slide 1 focused on the business problem and outcomes. Save implementation details for Slide 3.*

## Slide 2 — Demo Video (< 2 Minutes)
- **Embedded / Linked Recording:** `demo/northwind-doc-intelligence-demo.mp4` (replace with a public recording URL if hosted online).
- **Recording Storyboard (1:50 total):**
  - **0:00–0:25 (Before):** Show the five raw inputs under `samples/`; highlight legacy terms, filler, hype, and unresolved notes.
  - **0:25–1:05 (Offline Run):** Execute `python src/run_demo.py`. Show local fact retrieval and the initial -> final scores: Support 35 -> 100, Supply Chain 30 -> 100, Retail 20 -> 100, Finance 35 -> 100, and Admin 40 -> 100.
  - **1:05–1:50 (After & Gate):** Show reviewed Markdown/DITA outputs in `outputs/KB/demo/sample-3-retail-marketing/` and the Retail Sales Datasheet at `outputs/PMM/03-sales-datasheet.md`. Highlight zero terminology violations, traceable claims, and well-formed XML.
- **Run time:** The latest five-input offline run completed in 0.581 seconds without LLM or network calls.

*Recording checklist: Enable captions, hide unrelated tabs and notifications, and show only synthetic product names and data.*

## Slide 3 — Workshop Learnings and Repository
- **How Workshop Techniques Were Applied:**
  - **Reusable Skills (`.claude/skills/`):** Reused style, terminology, pre-review, and cleanup rules across five input types.
  - **Local Product Facts (`samples/product-access.md`):** Grounded Support Hub, Supply Chain, and Retail POS Sync claims; the Retail output cites the 2-second sync, device versions, and offline behavior.
  - **Custom MCP Validator (`mcp-server/validator.py`):** Ran local product-fact search, terminology checks, claim verification, and draft/DITA validation.
  - **Deterministic Demo (`src/run_demo.py`):** Used the same workflow for five module inputs, including a Retail Sales One-Pager; JSON reports record score changes and validation results.
- **Five PMM Deliverables, One Pipeline:**
  1. **Positioning + Messaging House:** Use approved facts and terminology as messaging guardrails; a dedicated template is future work.
  2. **Release Notes:** Reuse validated feature facts; a dedicated release-notes template is future work.
  3. **Sales One-Pager / Datasheet:** Demonstrated with Northwind Retail POS Sync.
  4. **Battlecard:** Recommended next step; not generated in this proof of concept.
  5. **Launch Brief:** Demonstrated as a fact-grounded Supply Chain feature brief, not a full GTM plan.
- **Limitation and Recommendation:** Keyword retrieval fits a small knowledge base. Evaluate semantic retrieval and add a GitHub pull-request workflow next.
- **Public GitHub Repository:** <https://github.com/Ravich01/document-intelligence>
- **Demo recording:** [Add the video link after recording.]
