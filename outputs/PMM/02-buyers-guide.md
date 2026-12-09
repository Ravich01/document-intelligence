# Northwind App v8.4: Buyer’s Guide

Version: 1.0  
Last updated: 2026-12-09

## Purpose

Use this guide to assess whether Northwind App v8.4 capabilities match your retail, supply chain, finance, support, and identity requirements. Confirm your own requirements and thresholds before comparing products.

## Evaluation Criteria

### Retail Inventory and Store Continuity

Ask how quickly a barcode scan updates online inventory and what happens during a network outage.

Northwind Retail POS Sync updates online storefront inventory within 2 seconds, routes curbside orders to the nearest store with stock, and queues transactions locally during Wi-Fi outages. Supported tablets run iOS 16 or later or Android 13 or later. [KB-04]

### Reorder Automation and Approval

Ask whether the system supports per-SKU reorder thresholds, validated imports, and approval rules for purchase orders.

Northwind Supply Chain supports SKU thresholds in `Inventory > Warehouse Rules`. Bulk CSV files are limited to 5 MB and require `sku_id`, `min_qty`, and `supplier_code` columns. Purchase orders above $10,000 require Finance Manager approval; approved orders transmit to the configured vendor EDI endpoint. [KB-03]

### Invoice Reconciliation

Ask which records are matched, how variances are handled, and which audit formats are available.

Northwind Finance matches approved purchase orders, Goods Receipt Notes, and vendor invoices. Variances up to 2% or $50 (whichever is lower) are auto-approved. Variances above $50 require review and approval by a user with the `Finance_Controller` role. Audit logs export as CSV or PDF. [KB-05]

### Customer Support Escalation

Ask which service tier is required for escalation and how agents notify customers.

Northwind Support Hub requires an active Enterprise SLA tier for Tier 2 escalation. Standard and Pro tiers do not create a Tier 2 queue item. Agents use the `ESC-99` canned response after a successful submission. [KB-02]

### Identity and Role Management

Ask which identity providers are supported, who can configure SSO, and how to reduce lockout risk during rollout.

Northwind Admin Center requires Organization Owner permissions for SAML 2.0 configuration. It supports Okta, Microsoft Entra ID, and Google Workspace. Test authentication with a non-admin account before enforcing SSO organization-wide. Supported role mappings include `Support_Agent`, `Supply_Planner`, `Store_Manager`, and `Finance_Controller`. [KB-06]

## Comparison Checklist

| Area | Northwind App v8.4 evidence |
|---|---|
| Storefront inventory sync | Within 2 seconds of barcode scan. [KB-04] |
| Offline register behavior | Queues transactions locally and syncs after connectivity returns. [KB-04] |
| Bulk reorder import | CSV, maximum 5 MB, with three required columns. [KB-03] |
| Purchase-order approval | Orders above $10,000 require Finance Manager approval. [KB-03] |
| Invoice variance handling | Auto-approval up to 2% or $50 (whichever is lower). [KB-05] |
| Audit export formats | CSV or PDF; legacy `.xls` exports were removed in v8.4. [KB-01] [KB-05] |
| SSO and roles | SAML 2.0, three supported identity providers, and four supported role mappings. [KB-06] |

## Confirm Before Purchase

- Check that your required devices and identity provider appear in the supported lists. [KB-04] [KB-06]
- Confirm that the Enterprise SLA tier meets your support escalation requirements. [KB-02]
- Confirm that your integrations can use the configured vendor EDI endpoint. [KB-03]
- Validate pricing, deployment effort, service commitments, and product availability: [MISSING INFO - NEED HUMAN]

## Source

Verified product statements cite [product-access.md](../../samples/product-access.md), chunks KB-01 through KB-06. This guide does not provide competitor comparisons or commercial terms.
