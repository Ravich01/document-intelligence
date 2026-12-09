# Northwind App PMM Messaging and Documentation Guide

Version: 1.0  
Last updated: 2026-12-09

## Purpose

Use this guide to create consistent, evidence-based Product Marketing Management (PMM) materials from Northwind App source content. The shared workflow can support launch briefs, release notes, Sales One-Pagers, positioning materials, and battlecards without inventing product claims.

## Source of truth

- Use [product-facts.md](../../samples/knowledge-base/product-facts.md) as the canonical source for general capabilities, limits, roles, prerequisites, and 26.12 release facts.
- Use [product-access.md](../../samples/product-access.md) for the v8.4 module facts cited in these PMM deliverables.
- Use [terms.csv](../../samples/terms.csv) for approved product names, UI wording, banned marketing terms, and placeholder handling.
- Treat source transcripts, wiki notes, and marketing copy as inputs to review, not as proof that a claim is true.
- If a claim or detail is absent from the verified facts, omit it or mark it `[MISSING INFO - NEED HUMAN]`.

## Messaging principles

1. **Name the audience and need.** State which role or workflow the material addresses, using only audience details supported by the source.
2. **Describe a capability before its benefit.** Explain what Northwind App does, then state the practical outcome supported by verified facts.
3. **Use evidence for proof points.** Add a `[KB-NN]` citation to each factual metric, requirement, role, supported device, or product behavior.
4. **Keep limits visible.** Include relevant eligibility, approval gates, file limits, supported devices, and known constraints near the related claim.
5. **Separate fact from positioning.** Do not turn a capability into an unsupported comparison, performance promise, customer result, or competitive advantage.
6. **Keep calls to action factual.** Use a CTA only when the source provides an approved action or destination. Otherwise mark it for human input.

## Verified messaging pillars

Use only the proof points relevant to the deliverable. Preserve the wording and values in the cited fact.

| Pillar | Approved proof points |
|---|---|
| Customer Support | AI-assisted ticket routing classifies incoming emails by urgency and assigns them to tier-1 or tier-2 queues. Automatic language detection and inline translation cover 25 supported languages. [KB-10] |
| Supply Chain | Lot traceability search resolves batch genealogy in under 3 seconds. Customs HS code validation flags missing invoice fields and tariff mismatches before dispatch. [KB-11] |
| Retail POS Sync | The legacy v1 export API was removed; integrations must use the v2 endpoint before upgrading. Scheduled exports are available. [KB-08] |
| Finance | The revenue recognition engine automates deferred revenue amortization schedules for multi-year contracts under ASC 606 and IFRS 15. [KB-09] |
| Admin Staff | HR-directory status changes can trigger onboarding and offboarding workflows that provision SSO accounts, assign module licenses, and revoke API tokens. [KB-07] |

## Deliverable guidance

### Positioning and messaging framework

- Organize the message as audience, need, capability, and verified proof.
- Keep differentiators and competitor comparisons out unless approved evidence is available.
- Document message pillars and prohibited claims separately so reviewers can check both.

### Launch brief

- Summarize what is changing, the affected module and audience, prerequisites, known limits, and verified proof points.
- Do not invent dates, launch channels, pricing, availability, or success metrics.
- Mark missing launch decisions for human completion.

### Release notes

- Describe only verified changes and their user impact.
- Separate new capabilities, changed behavior, and known limits when the source supports those categories.
- Do not describe a proposed or planned capability as released.

### Sales One-Pager or datasheet

- Lead with the supported use case, then present concise capabilities and proof points.
- Keep limits and eligibility close to the relevant claim.
- Do not promise outcomes such as revenue growth, complete accuracy, or universal compatibility unless verified.

### Competitive battlecard

- Use verified Northwind App facts for product capabilities and constraints.
- Do not infer competitor strengths, weaknesses, pricing, or customer results.
- Mark missing comparison evidence for human review rather than filling it with assumptions.

## Terminology and voice

- Write the product name as **Northwind App** and use approved module names from `terms.csv`.
- Use **sign in**, **select**, and **use** for the approved actions.
- Remove subjective hype and vague speed claims. Replace a speed claim only with an approved metric, such as the lot traceability search time in `[KB-11]`.
- Use direct, neutral language, active voice, and short sentences.
- Do not retain source filler, repeated text, unresolved `[TODO]` tags, or unsupported claims.

## Review before publication

- Confirm each factual statement has a valid citation and matches its cited chunk.
- Check that names and UI wording match `terms.csv`, and check each fact against its cited source chunk.
- Resolve or clearly mark missing information; do not make silent assumptions.
- Run the terminology and claim checks, then validate the Markdown and DITA output.
- Keep the review report with the deliverable and require human approval before external release.

<!-- approved=true -->
