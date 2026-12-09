# Northwind App v8.4: Capabilities Datasheet

Version: 1.0  
Last updated: 2026-12-09

## Overview

Northwind App v8.4 includes Retail POS Sync, Supply Chain, Finance, Customer Support, and Admin Center capabilities. [KB-01]

## Capabilities

### Retail POS Sync

- Barcode scans update online storefront inventory within 2 seconds. [KB-04]
- Curbside orders route to the nearest store with available stock. [KB-04]
- Supported tablets run iOS 16 or later or Android 13 or later. [KB-04]
- During Wi-Fi outages, the POS queues transactions locally and syncs them when connectivity returns. [KB-04]

### Supply Chain

- Warehouse managers set a minimum reorder threshold per SKU in `Inventory > Warehouse Rules`. [KB-03]
- Bulk CSV imports are limited to 5 MB and require `sku_id`, `min_qty`, and `supplier_code`. [KB-03]
- Purchase orders above $10,000 require Finance Manager approval. Orders at or below $10,000 release automatically. [KB-03]
- Approved purchase orders transmit to the configured vendor EDI endpoint. [KB-03]

### Finance

- The reconciliation queue matches approved purchase orders, Goods Receipt Notes, and vendor invoices. [KB-05]
- Variances up to 2% or $50 (whichever is lower) are auto-approved. Variances above $50 require review and approval by a `Finance_Controller`. [KB-05]
- Reconciliation audit logs export as CSV or PDF. [KB-05]

### Customer Support

- An active Enterprise SLA tier is required for Tier 2 ticket escalation. [KB-02]
- Agents send canned response `ESC-99` after a successful escalation. [KB-02]

### Admin Center

- Organization Owners configure SAML 2.0 SSO with Okta, Microsoft Entra ID, or Google Workspace. [KB-06]
- Administrators can test with a non-admin account before enforcing SSO organization-wide. [KB-06]
- Supported role mappings include `Support_Agent`, `Supply_Planner`, `Store_Manager`, and `Finance_Controller`. [KB-06]

## Technical Facts

| Specification | Verified detail |
|---|---|
| Release | Northwind App v8.4, October 2026. [KB-01] |
| Bulk reorder CSV | Maximum 5 MB; `sku_id`, `min_qty`, and `supplier_code` required. [KB-03] |
| Retail tablets | iOS 16 or later; Android 13 or later. [KB-04] |
| Reconciliation exports | CSV or PDF. [KB-05] |
| Legacy export format | `.xls` exports were removed in v8.4. [KB-01] |

## Next Step

Call to action and contact details: [MISSING INFO - NEED HUMAN]

## Source

Verified product statements cite [product-access.md](../../samples/product-access.md), chunks KB-01 through KB-06. No pricing, deployment, or service-level claims are included.
