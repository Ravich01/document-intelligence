# Day 8 Capstone Presentation (3 Slides)

## Slide 1 — Problem and Project
- **Title:** Northwind Document Intelligence Pipeline
- **The Problem:** Technical writers spend hours manually turning messy demo transcripts, legacy wiki dumps, and marketing copy into clean product documentation, risking outdated brand names (`AcmeCloud`), missing prerequisites, and unverified numbers.
- **Who It Affects:** Technical writers, information architects, and documentation reviewers managing multi-module software releases.
- **Inputs -> Outputs:**
  - **Inputs:** Synthetic demo transcripts and legacy wiki notes for Northwind App.
  - **Outputs:** Structured, rebranded Markdown topics, well-formed DITA-XML tasks, and a deterministic pre-review scorecard.
- **What "Good" Looks Like:** No legacy brand or banned terms, claims traceable to verified product facts, valid DITA-XML, and human sign-off before merge.

*Presenter rule: Keep Slide 1 focused on the problem and solution shape. Save technical components for Slide 3.*

## Slide 2 — Demo Video (< 2 Minutes)
- **Embedded / Linked Recording:** `demo/northwind-doc-intelligence-demo.mp4` (replace with the public recording URL if hosted online).
- **Recording Storyboard (1:50 total):**
  - **0:00–0:25 (Before):** Show the wiki input `samples/sample-2-wiki.md` with legacy terms, duplicate text, and a `[TODO]`, then the transcript `samples/sample-1-transcript.txt` with timestamps and filler.
  - **0:25–1:05 (Offline Run):** Execute `python src/run_demo.py`. Show local `[KB-XX]` retrieval, the initial scores (30/100 for the wiki and 60/100 for the transcript), and the final scores (90/100 for both).
  - **1:05–1:50 (After & Gate):** Open `outputs/demo/sample-1-wiki/draft-final.md` and `draft-final.dita`, then the corresponding files under `outputs/demo/sample-2-transcript/`. Show zero terminology violations, traceable claims, and well-formed XML.
- **Run time:** The deterministic demo completed in 0.151 seconds on the latest local run; the recording can use the remaining time to show the outputs.

*Recording checklist: Enable captions, hide unrelated browser tabs and notifications, and show only synthetic product names and data.*

## Slide 3 — Workshop Learnings and Repository
- **How Workshop Techniques Were Applied:**
  - **Reusable Skills (`.claude/skills/`):** Modularized drafting style, terminology and branding, pre-review, and cleanup/conversion rules.
  - **Orchestrator and Focused Sub-Agents:** Separated drafting, objective pre-review scoring, and cleanup/conversion, with human approval before publication.
  - **Custom Python MCP Server (`mcp-server/validator.py`):** Added deterministic tools for product-fact search, terminology checks, claim verification, and draft validation.
  - **Local Ground-Truth Retrieval:** Used product facts and terminology CSV data to ground UI paths, file limits, and thresholds.
- **What Worked, Limitations, and Recommendation:**
  - **Worked:** Both offline demo samples reached 90/100, with zero terminology violations, traceable claims, and well-formed DITA XML.
  - **Limitation and Next Step:** Keyword-based retrieval suits a small knowledge base. Continue by evaluating semantic retrieval and adding a GitHub pull-request workflow.
- **Public GitHub Repository:** <https://github.com/Ravich01/document-intelligence>
- **Demo recording:** [Add the video link after recording.]
