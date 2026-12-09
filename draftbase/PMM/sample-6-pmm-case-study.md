# Case Study: Harborline Retailers Unifies Store Inventory and Reordering with Northwind App

**Customer:** Harborline Retailers (fictional, synthetic multi-location retail chain)  
**Industry:** Omnichannel retail and distribution  
**Product:** Northwind App v8.4 (Retail POS Sync, Supply Chain, Finance, and Admin Center modules) [KB-01]

> **Synthetic scenario:** Harborline Retailers and its operating context are fictional. Product capabilities and limits below are based on the verified facts in [product-access.md](../../samples/product-access.md). This is not a real customer testimonial or a report of measured customer results.

## Executive Summary

In this synthetic scenario, Harborline Retailers uses Northwind App v8.4 to coordinate store inventory updates, warehouse replenishment, invoice matching, and role-based access. Barcode scans update online inventory within 2 seconds. Purchase orders at or below $10,000 release automatically, while higher-value orders require Finance Manager approval. [KB-01] [KB-03] [KB-04]

## The Challenge

In the scenario, store associates, warehouse planners, and accounting clerks relied on separate workflows:

- Store registers and the online storefront did not share inventory updates in real time.
- Warehouse managers checked SKU reorder thresholds manually and needed a consistent bulk-import format.
- Accounting clerks matched purchase orders, Goods Receipt Notes, and vendor invoices during month-end close.
- Store and finance teams needed role assignments across modules.

These are fictional scenario details, not independently verified customer findings.

## The Solution

Harborline uses four Northwind App v8.4 capabilities in the scenario:

1. **Retail POS Sync:** Store associates use iPad tablets running iOS 16 or later, or Android tablets running Android 13 or later. Barcode scans update online storefront inventory within 2 seconds, and curbside orders route to the nearest store with available stock. During Wi-Fi outages, the POS queues transactions locally and syncs them when connectivity returns. [KB-04]
2. **Supply Chain:** Warehouse managers set a minimum reorder threshold per SKU in `Inventory > Warehouse Rules`. Bulk CSV files must be no larger than 5 MB and include `sku_id`, `min_qty`, and `supplier_code`. Purchase orders at or below $10,000 release automatically; orders above $10,000 require Finance Manager approval. Approved purchase orders transmit to the configured vendor EDI endpoint. [KB-03]
3. **Finance:** Accounting clerks use `Finance > Accounts Payable > Reconciliation Queue` to match approved purchase orders, Goods Receipt Notes, and vendor invoices. Variances up to 2% or $50 (whichever is lower) are auto-approved. Variances above $50 require review and approval by a user with the `Finance_Controller` role. Audit logs export as CSV or PDF. [KB-05]
4. **Admin Center:** An Organization Owner configures SAML 2.0 single sign-on, tests it with a non-admin account before enforcing it, and maps identity-provider groups to Northwind roles such as `Supply_Planner`, `Store_Manager`, and `Finance_Controller`. Microsoft Entra ID is a supported identity provider. [KB-06]

## Supported Outcomes in This Scenario

- Barcode scans update online storefront inventory within 2 seconds. [KB-04]
- POS transactions queue locally during Wi-Fi outages and sync after connectivity returns. [KB-04]
- Purchase orders above $10,000 require Finance Manager approval before release. [KB-03]
- Invoice matching applies the documented variance thresholds and role-based review. [KB-05]
- Northwind App v8.4 supports CSV and PDF exports; legacy `.xls` exports were removed. [KB-01] [KB-05]

The outcomes above describe product behavior applied to a fictional scenario. They are not measured customer results.

> “Barcode scans update online inventory within 2 seconds, and purchase orders at or below $10,000 release automatically.” [KB-03] [KB-04]
>
> — Illustrative synthetic quote; not a real customer testimonial

## Source Notes

- Product version, modules, and export formats: [KB-01](../../samples/product-access.md#kb-01-platform-overview--release-baseline)
- Supply Chain workflows and limits: [KB-03](../../samples/product-access.md#kb-03-supply-chain-module-automated-low-stock-reordering)
- Retail POS Sync behavior and supported devices: [KB-04](../../samples/product-access.md#kb-04-retail-module-northwind-retail-pos-sync)
- Finance reconciliation and export behavior: [KB-05](../../samples/product-access.md#kb-05-finance-module-month-end-3-way-invoice-reconciliation)
- SSO requirements and role mapping: [KB-06](../../samples/product-access.md#kb-06-admin-center-saml-20-sso--role-mapping)

<!-- approved=true -->
