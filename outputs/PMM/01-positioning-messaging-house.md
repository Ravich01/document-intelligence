# Northwind App v8.4: Positioning and Messaging House

Version: 1.0  
Last updated: 2026-12-09

## Positioning Statement

- **Audience:** [MISSING INFO - NEED HUMAN]
- **Need:** [MISSING INFO - NEED HUMAN]
- **Product:** Northwind App v8.4 includes Retail POS Sync, Supply Chain, Finance, Customer Support, and Admin Center capabilities. [KB-01]
- **Supported value:** Store inventory updates within 2 seconds of a barcode scan; SKU-level reorder thresholds; three-way invoice matching; support-ticket escalation; and SAML 2.0 role mapping. [KB-02] [KB-03] [KB-04] [KB-05] [KB-06]
- **Competitive alternative:** [MISSING INFO - NEED HUMAN]

## Messaging House

### Core Message

Northwind App v8.4 provides workflows for retail inventory updates, purchase-order approvals, invoice reconciliation, support escalation, and identity management. [KB-01] [KB-02] [KB-03] [KB-04] [KB-05] [KB-06]

### Pillar 1: Retail Inventory and Reordering

Barcode scans update online storefront inventory within 2 seconds. Curbside orders route to the nearest store with available stock. [KB-04]

Warehouse managers set reorder thresholds per SKU. Bulk CSV imports use `sku_id`, `min_qty`, and `supplier_code`, with a 5 MB maximum. Purchase orders above $10,000 require Finance Manager approval. [KB-03]

### Pillar 2: Finance and Support Controls

Northwind Finance auto-approves invoice variances up to 2% or $50 (whichever is lower). Variances above $50 require review and approval by a `Finance_Controller`. [KB-05]

Support agents can escalate tickets for customers with an Enterprise SLA tier and send the `ESC-99` canned response. [KB-02]

### Pillar 3: Identity and Audit Exports

Organization Owners can configure SAML 2.0 SSO with Okta, Microsoft Entra ID, or Google Workspace. They can test with a non-admin account before enforcement and map groups to supported Northwind roles. [KB-06]

Reconciliation audit logs export as CSV or PDF. Northwind App v8.4 removed legacy `.xls` exports. [KB-01] [KB-05]

## Messaging Guardrails

| Approved statement | Evidence |
|---|---|
| Barcode scans update online inventory within 2 seconds. | [KB-04] |
| Purchase orders above $10,000 require Finance Manager approval. | [KB-03] |
| Reconciliation variances use the documented 2% or $50 threshold. | [KB-05] |
| Organization Owners can test SSO with a non-admin account before enforcement. | [KB-06] |

Do not claim competitor advantages, customer results, supported integrations, deployment timelines, or performance metrics unless a verified source supports them.

## Decisions Needed

- Confirm target audience and buyer roles: [MISSING INFO - NEED HUMAN]
- Approve the competitive alternative and comparison evidence: [MISSING INFO - NEED HUMAN]
- Approve the final positioning statement: [MISSING INFO - NEED HUMAN]

## Source

Verified product statements cite [product-access.md](../../samples/product-access.md), chunks KB-01 through KB-06. Audience and positioning decisions remain unverified.
