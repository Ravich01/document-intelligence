# Northwind App 26.12: launch brief

Version: 1.0
Last updated: 2026-12-09

## Summary

Northwind App 26.12 released changes for five modules. This brief lists what changes, required actions, and known issues. [KB-07] [KB-08] [KB-09] [KB-10] [KB-11]

## What is changing

- Admin Staff: 10 new or improved items and 4 fixed items. [KB-07]
- Retail: 2 new or improved items and 2 fixed items. [KB-08]
- Finance: 4 new or improved items and 2 fixed items. [KB-09]
- Customer Support: 9 new or improved items and 3 fixed items. [KB-10]
- Supply Chain: 13 new or improved items and 4 fixed items. [KB-11]

## Actions required

- Connect HRIS directory sync in Identity Settings (Admin Staff). [KB-07]
- Set inactivity threshold in License Management (Admin Staff). [KB-07]
- Check notification settings after update (Admin Staff). [KB-07]
- Migrate to v2 export endpoint before upgrading (Retail). [KB-08]
- Enable Ship-to-Home Routing in Store Fulfillment Settings (Retail). [KB-08]
- Enable the Knowledge Base widget in Portal Settings (Customer Support). [KB-10]
- Configure the CSAT delay timer in Notification Settings (Customer Support). [KB-10]
- Enable HS Code Pre-Check in Compliance Settings (Supply Chain). [KB-11]
- Configure default carrier return accounts in Warehouse Settings (Supply Chain). [KB-11]
- Review and update lead-time buffers in Inventory Rules (Supply Chain). [KB-11]
- Configure carrier free-time thresholds in Freight Rules (Supply Chain). [KB-11]

## Known issues

- Known issue: Notifications may arrive up to 5 minutes late on Android (Android users). Action: Check notification settings after update. [KB-07]
- Known issue: Audit trail export may truncate user approval timestamps for journal entries exceeding 200 line items (Finance administrators). Action: None. [KB-09]
- Known issue: Dead-stock ageing reports excluding quarantined inventory held in bonded storage locations (Inventory planners). Action: None. [KB-11]

## Not yet released

Do not publish these items until they are released. Source: product team review and draft files.

- Added dark mode option in Settings (Admin Staff, In draft, consoliddraft.html). Not for publication.
- Added role-based access control (RBAC) policy templates allowing administrators to clone permission sets across regional departments in one click (Admin Staff, In draft, consoliddraft.html). Not for publication.
- Fixed crash when exporting empty reports (Admin Staff, In draft, consoliddraft.html). Not for publication.
- Omnichannel buy-online-pickup-in-store (BOPIS) orchestration reserves local store inventory in real time and sends automated SMS pickup QR codes to shoppers (Retail, In draft, consoliddraft.html). Not for publication.
- Added mobile point-of-sale (mPOS) contactless tap-to-pay checkout so floor staff can process split-tender payments anywhere in the store (Retail, In draft, consoliddraft.html). Not for publication.
- Dynamic markdown optimizer recommends automated clearance price tiers based on sell-through velocity, seasonal end dates, and regional stock levels (Retail, In draft, consoliddraft.html). Not for publication.
- Loyalty rewards engine now applies tiered birthday multipliers and instant point redemptions across both e-commerce carts and in-store registers (Retail, In draft, consoliddraft.html). Not for publication.
- Planogram compliance scanner compares shelf photos against store-specific merchandising layouts to highlight missing facings and misplaced price tags (Retail, In draft, consoliddraft.html). Not for publication.
- End-of-day register reconciliation report groups cash drawer variances, gift card activations, and voided transactions by cashier shift (Retail, In draft, consoliddraft.html). Not for publication.
- Fixed an issue where promotional buy-one-get-one (BOGO) discounts failed to recalculate when a shopper removed an eligible item at checkout (Retail, In draft, consoliddraft.html). Not for publication.
- Resolved barcode scanner timeouts when reading damaged or low-contrast GS1-128 labels on apparel hangtags (Retail, In draft, consoliddraft.html). Not for publication.
- Fixed offline POS queue sync conflicts that duplicated loyalty point accruals after temporary store Wi-Fi outages (Retail, In draft, consoliddraft.html). Not for publication.
- Automated three-way invoice matching reconciles purchase orders, goods receipt notes, and vendor invoices before releasing payment approvals (Finance, In draft, consoliddraft.html). Not for publication.
- Added multi-currency bank feed synchronization with automated daily FX rate lock-ins for intercompany settlements (Finance, In draft, consoliddraft.html). Not for publication.
- Corporate credit card expense auto-categorization maps merchant category codes directly to general ledger cost centers and flags policy violations (Finance, In draft, consoliddraft.html). Not for publication.
- Tax calculation engine updated to support automated e-invoicing schema validation and withholding tax rules across 18 additional jurisdictions (Finance, In draft, consoliddraft.html). Not for publication.
- Fixed asset depreciation calculator supports mid-quarter convention adjustments and automated disposal gain/loss journal postings (Finance, In draft, consoliddraft.html). Not for publication.
- Fixed an issue where partial customer credit memos failed to reduce open invoice balances on aged receivables summary reports (Finance, In draft, consoliddraft.html). Not for publication.
- Resolved unrealized foreign exchange gain/loss miscalculations when revaluing multi-currency vendor accruals at period end (Finance, In draft, consoliddraft.html). Not for publication.
- Resolved intercompany elimination entries failing to auto-balance when subsidiary entities used differing fiscal year-end calendars (Finance, In draft, consoliddraft.html). Not for publication.
- Dynamic port congestion rerouting suggests alternate maritime ports and inland rail hubs when vessel dwell times exceed 72 hours (Supply Chain, In draft, consoliddraft.html). Not for publication.
- Added multi-tier supplier risk heatmaps tracking geopolitical alerts, weather disruptions, and single-source component dependencies (Supply Chain, In draft, consoliddraft.html). Not for publication.
- Cycle count variance workflows allow warehouse supervisors to approve or recount bin discrepancies directly from handheld RF scanners (Supply Chain, In draft, consoliddraft.html). Not for publication.
- Cold-chain telemetry logs display temperature excursion timestamps alongside carrier handover checkpoints (Supply Chain, In draft, consoliddraft.html). Not for publication.
- Dock door appointment scheduler automatically adjusts unloading slot durations based on pallet count and hazardous material flags (Supply Chain, In draft, consoliddraft.html). Not for publication.
- Webhook payloads for ERP inventory syncs now include warehouse zone codes and batch expiration dates (Supply Chain, In draft, consoliddraft.html). Not for publication.
- Fixed an issue where cross-docking transfer orders failed to generate pick tickets when inbound containers arrived ahead of schedule (Supply Chain, In draft, consoliddraft.html). Not for publication.
- Resolved timeout errors when exporting quarterly supplier on-time-in-full (OTIF) audit logs exceeding 50,000 rows (Supply Chain, In draft, consoliddraft.html). Not for publication.

## Enablement and readiness

- Launch date, approvers, and channels: [MISSING INFO - NEED HUMAN]
- Sales and support enablement materials: [MISSING INFO - NEED HUMAN]

<!-- approved=true -->
