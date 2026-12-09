# Northwind App 26.12 release notes

Version: 26.12
Last updated: 2026-12-09

## Overview

This topic lists the released changes in Northwind App 26.12 for the five modules: Admin Staff, Retail, Finance, Customer Support, and Supply Chain.

## Admin Staff Module

### What's New

- Added dark mode option in admin system settings (All users). Action: None. [KB-07]
- Automated employee onboarding and offboarding workflows provision SSO accounts, assign module licenses, and revoke API tokens based on HR directory status changes (IT administrators). Action: Connect HRIS directory sync in Identity Settings. [KB-07]
- Visitor management and desk-booking portal lets office coordinators issue temporary building badges and track daily workspace occupancy (Office administrators). Action: None. [KB-07]

### Improvements

- Faster sign in on slow networks (Mobile users). Action: None. [KB-07]
- Dashboard loads 40% faster for large teams (Team admins). Action: None. [KB-07]
- Improved search relevance (All users). Action: None. [KB-07]
- Centralized audit log viewer supports filtering user sign in events, permission escalations, and configuration edits by IP address and date range (Security administrators). Action: None. [KB-07]
- Bulk user import wizard validates email uniqueness, department codes, and manager hierarchies before creating staff profiles (HR administrators). Action: None. [KB-07]
- Automated license utilization alerts notify department heads when inactive user seats exceed 30 days so unused licenses can be reclaimed (System administrators). Action: Set inactivity threshold in License Management. [KB-07]
- Facility maintenance ticketing routes IT hardware, HVAC, and office supply requests to designated vendor queues with SLA tracking (Facilities coordinators). Action: None. [KB-07]

### Fixed Issues

- Fixed dashboard not saving preferences (All users). Action: None. [KB-07]
- Fixed an issue where SAML 2.0 single sign-on sessions expired prematurely when users switched between sub-modules in separate browser tabs (IT administrators). Action: None. [KB-07]
- Resolved CSV export formatting errors that dropped leading zeros from employee badge IDs and cost-center codes (HR administrators). Action: None. [KB-07]
- Fixed custom email notification templates reverting to default branding after system maintenance updates (System administrators). Action: None. [KB-07]

### Known Issues

- Notifications may arrive up to 5 minutes late on Android (Android users). Action: Check notification settings after update. [KB-07]

## Retail Module

### What's New

- Added scheduled exports (Team admins). Action: None. [KB-08]

### Improvements

- Sign in now remembers device for 30 days (All users). Action: None. [KB-08]

### Fixed Issues

- Fixed incorrect time zone on weekly reports (Analysts). Action: None. [KB-08]
- Endless-aisle kiosk mode allows out-of-stock sizes or colors to be ordered at the register with free ship-to-home fulfillment (Store associates). Action: Enable Ship-to-Home Routing in Store Fulfillment Settings. [KB-08]

### Breaking Changes

- Removed legacy v1 export API; use the v2 export endpoint instead (Integration developers). Action: Migrate to v2 export endpoint before upgrading. [KB-08]

## Finance Module

### What's New

- ASC 606 and IFRS 15 revenue recognition engine automates deferred revenue amortization schedules for multi-year subscription contracts (Revenue accountants). Action: None. [KB-09]
- Real-time cash flow forecasting dashboard models 13-week liquidity projections using open receivables, scheduled payables, and payroll commitments (Financial planners). Action: None. [KB-09]

### Improvements

- Accounts receivable dunning workflows allow customizable escalation cadences and automated payment link generation based on customer risk scores (Accounts receivable specialists). Action: None. [KB-09]
- General ledger journal entry bulk uploader validates balanced debit and credit totals and active account codes prior to posting (Staff accountants). Action: None. [KB-09]

### Fixed Issues

- Month-end close checklist tracks sub-ledger lock dependencies across accounts receivable, accounts payable, and fixed assets with automated sign-off alerts (Finance controllers). Action: None. [KB-09]
- Fixed duplicate ACH payment batch submissions when a treasury approver clicked Submit twice during slow gateway responses (Treasury analysts). Action: None. [KB-09]

### Known Issues

- Audit trail export may truncate user approval timestamps for journal entries exceeding 200 line items (Finance administrators). Action: None. [KB-09]

## Customer Support Module

### What's New

- AI-assisted ticket routing automatically classifies incoming customer emails by urgency and assigns them to the right tier-1 or tier-2 queue (Support agents). Action: None. [KB-10]
- Added multi-channel conversation merging so agents can combine live chat, email, and phone logs from the same customer into one timeline (Support agents). Action: None. [KB-10]
- New self-service Knowledge Base widget allows customers to search troubleshooting articles directly inside the support portal before submitting a ticket (Support administrators). Action: Enable the Knowledge Base widget in Portal Settings. [KB-10]
- Added real-time sentiment analysis indicators on incoming chat transcripts to flag frustrated customers for priority supervisor escalation (Support agents). Action: None. [KB-10]

### Improvements

- SLA countdown timer now pauses automatically when a ticket status is set to Awaiting Customer Response and resumes upon reply (Support agents). Action: None. [KB-10]
- Canned response templates support dynamic customer variables such as account tier, open order ID, and regional support hours (Support agents). Action: None. [KB-10]
- CSAT survey triggers can be configured to send after a custom delay window rather than immediately upon ticket closure (Support administrators). Action: Configure the CSAT delay timer in Notification Settings. [KB-10]
- Agent collision detection displays a live banner when two agents open or type in the same customer ticket simultaneously (Support agents). Action: None. [KB-10]
- Added automatic language detection and inline machine translation for incoming customer chat and email messages across 25 supported languages (Support agents). Action: None. [KB-10]

### Fixed Issues

- Fixed an issue where inline screenshots pasted into ticket replies failed to render for customers using desktop email clients (Support agents). Action: None. [KB-10]
- Resolved duplicate webhook notifications triggered when a support supervisor reassigned a ticket across regional queues (Support administrators). Action: None. [KB-10]
- Fixed filter pagination on the Escalated Tickets dashboard when viewing more than 500 open records (Support agents). Action: None. [KB-10]

## Supply Chain Module

### What's New

- Real-time carrier exception alerts notify logistics coordinators when a shipment is delayed at customs or misses a scheduled hub scan (Logistics coordinators). Action: None. [KB-11]
- Added vendor SLA scorecard view to track on-time delivery rates, ASN accuracy, and defect claims across suppliers (Procurement specialists). Action: None. [KB-11]
- Purchase order discrepancy resolver highlights quantity and unit-price mismatches between ASN manifests and warehouse receiving logs (Warehouse operators). Action: None. [KB-11]
- Automated customs HS code validation flags missing commercial invoice fields and tariff mismatches before cross-border dispatch (Trade compliance specialists). Action: Enable HS Code Pre-Check in Compliance Settings. [KB-11]
- Demand forecasting engine incorporates promotional lift overrides and regional holiday calendars for SKU replenishment runs (Inventory planners). Action: None. [KB-11]

### Improvements

- Automated RMA and reverse-logistics label generation allows warehouse teams to issue return shipping labels directly from a damaged-goods claim (Warehouse operators). Action: Configure default carrier return accounts in Warehouse Settings. [KB-11]
- Safety stock threshold alerts now factor in regional transit lead times and seasonal demand spikes (Inventory planners). Action: Review and update lead-time buffers in Inventory Rules. [KB-11]
- Bulk CSV import for freight rate cards validates currency codes and weight brackets before committing updates (Logistics coordinators). Action: None. [KB-11]
- Lot traceability search now resolves backward and forward batch genealogy across raw materials, sub-assemblies, and finished goods in under 3 seconds (Quality assurance teams). Action: None. [KB-11]
- Demurrage and detention cost estimator calculates daily container storage penalties 48 hours prior to free-time expiration (Logistics coordinators). Action: Configure carrier free-time thresholds in Freight Rules. [KB-11]
- Resolved currency conversion rounding errors on multi-leg air freight invoices billed in EUR and settled in USD (Procurement specialists). Action: None. [KB-11]
- Fixed duplicate carrier webhook status updates that caused delivered pallets to revert to In Transit on the Control Tower map (Logistics coordinators). Action: None. [KB-11]
- Added automated carbon footprint calculation per shipment leg to track Scope 3 emissions across ocean, air, and road carriers (Logistics coordinators). Action: None. [KB-11]

### Fixed Issues

- Fixed an issue where split shipments across multiple containers showed partial fulfillment as closed in the vendor portal (Logistics coordinators). Action: None. [KB-11]
- Resolved EDI 856 parsing failures when supplier tracking numbers contained alphanumeric prefixes (Supply chain administrators). Action: None. [KB-11]
- Fixed inventory allocation locks that remained active after a backordered transfer request was canceled (Inventory planners). Action: None. [KB-11]
- Fixed unit-of-measure conversion mismatches when supplier Advance Shipping Notices listed cartons instead of individual eaches (Warehouse operators). Action: None. [KB-11]

### Known Issues

- Dead-stock ageing reports excluding quarantined inventory held in bonded storage locations (Inventory planners). Action: None. [KB-11]

<!-- approved=true -->
