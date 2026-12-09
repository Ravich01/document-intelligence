# Northwind App v8.4: Competitive Battlecard

Version: 1.0  
Last updated: 2026-12-09

> **Draft status:** This battlecard contains verified Northwind App facts only. Competitor names, capabilities, weaknesses, pricing, and comparative claims require human-sourced evidence.

## Positioning Summary

Northwind App v8.4 provides documented workflows for retail inventory updates, warehouse reorder approvals, invoice reconciliation, support escalation, and SAML role mapping. [KB-01] [KB-02] [KB-03] [KB-04] [KB-05] [KB-06]

## Competitive Comparison

| Evaluation area | Northwind App v8.4 verified fact | Competitor evidence |
|---|---|---|
| Store-to-web inventory | Barcode scans update storefront inventory within 2 seconds. [KB-04] | [MISSING INFO - NEED HUMAN] |
| Offline checkout | Transactions queue locally during Wi-Fi outages and sync after connectivity returns. [KB-04] | [MISSING INFO - NEED HUMAN] |
| Reorder approvals | Orders above $10,000 require Finance Manager approval. [KB-03] | [MISSING INFO - NEED HUMAN] |
| Invoice matching | Variances up to 2% or $50 (whichever is lower) are auto-approved. [KB-05] | [MISSING INFO - NEED HUMAN] |
| Identity and access | Supports SAML 2.0 with Okta, Microsoft Entra ID, and Google Workspace. [KB-06] | [MISSING INFO - NEED HUMAN] |
| Export formats | Reconciliation audit logs export as CSV or PDF. [KB-05] | [MISSING INFO - NEED HUMAN] |

## Discovery Questions

1. How quickly does a barcode scan update your online inventory? Northwind App v8.4 updates it within 2 seconds. [KB-04]
2. How do you handle purchase-order approvals above $10,000? Northwind App requires Finance Manager approval above that amount. [KB-03]
3. How do you review invoice variances and export reconciliation audit logs? Northwind Finance applies the documented thresholds and supports CSV or PDF exports. [KB-05]
4. Which identity providers and role mappings must your organization support? Northwind Admin Center supports the providers and roles listed in its verified facts. [KB-06]

## Objection Responses

### “We need offline register support.”

Northwind Retail POS Sync queues transactions locally during Wi-Fi outages and syncs them when connectivity returns. [KB-04]

### “We need control over high-value purchase orders.”

Purchase orders above $10,000 require Finance Manager approval before release. [KB-03]

### “We need to test SSO before rollout.”

Organization Owners can test authentication with a non-admin account before enforcing SSO organization-wide. [KB-06]

## Human Research Needed

- Identify the approved competitor set and source references: [MISSING INFO - NEED HUMAN]
- Verify each competitor capability, limitation, price, and claim: [MISSING INFO - NEED HUMAN]
- Obtain approval for comparative statements before external use: [MISSING INFO - NEED HUMAN]

## Source

Northwind App statements cite [product-access.md](../../samples/product-access.md), chunks KB-01 through KB-06. This draft does not assert competitor capabilities.
