# Datasheet: Northwind App 26.12

Version: 1.0
Last updated: 2026-12-09

## Overview

Northwind App 26.12 includes released changes across five modules. [KB-07] [KB-08] [KB-09] [KB-10] [KB-11]

## Features

- Added dark mode option in admin system settings (All users). Action: None. [KB-07]
- Automated employee onboarding and offboarding workflows provision SSO accounts, assign module licenses, and revoke API tokens based on HR directory status changes (IT administrators). Action: Connect HRIS directory sync in Identity Settings. [KB-07]
- Visitor management and desk-booking portal lets office coordinators issue temporary building badges and track daily workspace occupancy (Office administrators). Action: None. [KB-07]
- Added scheduled exports (Team admins). Action: None. [KB-08]
- ASC 606 and IFRS 15 revenue recognition engine automates deferred revenue amortization schedules for multi-year subscription contracts (Revenue accountants). Action: None. [KB-09]
- Real-time cash flow forecasting dashboard models 13-week liquidity projections using open receivables, scheduled payables, and payroll commitments (Financial planners). Action: None. [KB-09]
- AI-assisted ticket routing automatically classifies incoming customer emails by urgency and assigns them to the right tier-1 or tier-2 queue (Support agents). Action: None. [KB-10]
- Added multi-channel conversation merging so agents can combine live chat, email, and phone logs from the same customer into one timeline (Support agents). Action: None. [KB-10]
- New self-service Knowledge Base widget allows customers to search troubleshooting articles directly inside the support portal before submitting a ticket (Support administrators). Action: Enable the Knowledge Base widget in Portal Settings. [KB-10]
- Added real-time sentiment analysis indicators on incoming chat transcripts to flag frustrated customers for priority supervisor escalation (Support agents). Action: None. [KB-10]
- Real-time carrier exception alerts notify logistics coordinators when a shipment is delayed at customs or misses a scheduled hub scan (Logistics coordinators). Action: None. [KB-11]
- Added vendor SLA scorecard view to track on-time delivery rates, ASN accuracy, and defect claims across suppliers (Procurement specialists). Action: None. [KB-11]
- Purchase order discrepancy resolver highlights quantity and unit-price mismatches between ASN manifests and warehouse receiving logs (Warehouse operators). Action: None. [KB-11]
- Automated customs HS code validation flags missing commercial invoice fields and tariff mismatches before cross-border dispatch (Trade compliance specialists). Action: Enable HS Code Pre-Check in Compliance Settings. [KB-11]
- Demand forecasting engine incorporates promotional lift overrides and regional holiday calendars for SKU replenishment runs (Inventory planners). Action: None. [KB-11]

## Requirements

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

## Limits

- Known issue: Notifications may arrive up to 5 minutes late on Android (Android users). Action: Check notification settings after update. [KB-07]
- Breaking change: Removed legacy v1 export API; use the v2 export endpoint instead (Integration developers). Action: Migrate to v2 export endpoint before upgrading. [KB-08]
- Known issue: Audit trail export may truncate user approval timestamps for journal entries exceeding 200 line items (Finance administrators). Action: None. [KB-09]
- Known issue: Dead-stock ageing reports excluding quarantined inventory held in bonded storage locations (Inventory planners). Action: None. [KB-11]

## Pricing and ordering

Pricing, packaging, and ordering: [MISSING INFO - NEED HUMAN]

<!-- approved=true -->
