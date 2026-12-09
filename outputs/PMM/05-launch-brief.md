# Northwind App v8.4: Internal Launch Brief

Version: 1.0  
Last updated: 2026-12-09

## Launch Details

- **Release:** Northwind App v8.4, October 2026. [KB-01]
- **Launch date and availability:** [MISSING INFO - NEED HUMAN]
- **Owner and approvers:** [MISSING INFO - NEED HUMAN]
- **Audience and regions:** [MISSING INFO - NEED HUMAN]
- **Launch goals and success measures:** [MISSING INFO - NEED HUMAN]

## Summary

Northwind App v8.4 covers Support Hub, Supply Chain, Retail POS Sync, Finance, and Admin Center. The release includes the capabilities and operational limits below. [KB-01]

## Release Scope

- **Retail POS Sync:** Barcode scans update online inventory within 2 seconds. Curbside orders route to the nearest store with available stock. Transactions queue locally during Wi-Fi outages. Supported tablets run iOS 16 or later or Android 13 or later. [KB-04]
- **Supply Chain:** Warehouse managers set per-SKU reorder thresholds and import CSV files up to 5 MB. Files require `sku_id`, `min_qty`, and `supplier_code`. Orders above $10,000 require Finance Manager approval before release. [KB-03]
- **Finance:** The reconciliation queue matches purchase orders, Goods Receipt Notes, and vendor invoices. Variances up to 2% or $50 (whichever is lower) are auto-approved. Variances above $50 require review and approval by a `Finance_Controller`. [KB-05]
- **Customer Support:** An Enterprise SLA tier is required for Tier 2 escalation. Agents send canned response `ESC-99` after successful submission. [KB-02]
- **Admin Center:** Organization Owners configure SAML 2.0 with supported identity providers and test a non-admin account before organization-wide enforcement. [KB-06]

## Customer and Operational Guardrails

- Legacy `.xls` exports were removed in v8.4. Reconciliation audit logs export as CSV or PDF. [KB-01] [KB-05]
- Bulk reorder CSV files larger than 5 MB exceed the documented limit. [KB-03]
- Standard and Pro SLA tiers do not create a Tier 2 escalation queue item. Confirm the Enterprise prerequisite before directing customers through escalation. [KB-02]
- Test SSO with a non-admin account before enforcing it organization-wide. [KB-06]

## Enablement and Readiness

- Product claims in this brief cite the supplied product-access facts.
- Terminology check: Passed with no violations.
- Product, legal, and support approvals: [MISSING INFO - NEED HUMAN]
- Sales and support enablement materials: [MISSING INFO - NEED HUMAN]
- Customer announcement, channels, pricing, and launch metrics: [MISSING INFO - NEED HUMAN]

## Source

Verified product statements cite [product-access.md](../../samples/product-access.md), chunks KB-01 through KB-06. Release coordination and commercial details require human confirmation.
