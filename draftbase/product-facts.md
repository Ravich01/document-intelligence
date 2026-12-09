# Northwind App Product Facts

Version: 3.2 baseline with 26.12 release facts (synthetic demo data)
Last updated: 2026-12-09

<!-- KB-01 -->
## Sign in
Open the Northwind App sign-in page in your browser. Enter your work email address and password. Select Sign in.
Limit: five failed sign-in attempts lock the account for 15 minutes.

<!-- KB-02 -->
## Forgot password
On the sign-in page, select Forgot password. Enter your work email address. The app sends a reset link that is valid for 30 minutes.

<!-- KB-03 -->
## Two-step verification
Go to Settings > Security > Two-step verification. Select Turn on. Scan the QR code with an authenticator app, then enter the six-digit code.

<!-- KB-04 -->
## Create a project
Select New project on the Home page. Enter a project name of up to 80 characters. Select Create.
Limit: 500 projects per workspace.

<!-- KB-05 -->
## Export a project
Open the project. Select Export and choose CSV or PDF. CSV exports support up to 10,000 rows. Split larger exports by date range.

<!-- KB-06 -->
## Known limits
Supported browsers are the latest two versions of Chrome, Firefox, Edge, and Safari. The session times out after 8 hours of inactivity.

<!-- KB-07 -->
## Admin Staff Module 26.12
Source: `consolidcomplete.html`, Northwind Admin Staff Module 26.12 Release Notes.
- System settings include a dark mode option for all users.
- HR-directory status changes can trigger automated employee onboarding and offboarding. The workflows provision SSO accounts, assign module licenses, and revoke API tokens. IT administrators connect HRIS directory sync in Identity Settings.
- Office administrators can issue temporary visitor badges and track daily workspace occupancy through visitor management and desk booking.
- Dashboard loads are reported as 40% faster for large teams. Search relevance is improved.
- The audit log viewer filters user sign-in events, permission escalations, and configuration edits by IP address and date range.
- The bulk user import wizard validates email uniqueness, department codes, and manager hierarchies before creating staff profiles.
- License utilization alerts notify department heads when inactive user seats exceed 30 days. System administrators set the inactivity threshold in License Management.
- Facility maintenance ticketing routes IT hardware, HVAC, and office supply requests to designated vendor queues with SLA tracking.
- Fixed issues include dashboard preferences not saving, premature SAML session expiry across sub-module tabs, CSV exports dropping leading zeros, and email templates reverting to default branding after maintenance.
- Android notifications may arrive up to 5 minutes late. The release notes advise users to check notification settings after updating.

<!-- KB-08 -->
## Retail Module 26.12
Source: `consolidcomplete.html`, Northwind Retail Module 26.12 Release Notes.
- The legacy v1 export API was removed. Integration developers must use the v2 export endpoint before upgrading.
- Team administrators can use scheduled exports.
- Sign in remembers a device for 30 days.
- Weekly report time-zone display was fixed.
- Endless-aisle kiosk mode lets store associates order out-of-stock sizes or colors at the register for free ship-to-home fulfillment. Enable Ship-to-Home Routing in Store Fulfillment Settings.

<!-- KB-09 -->
## Finance Module 26.12
Source: `consolidcomplete.html`, Northwind Finance Module 26.12 Release Notes.
- The revenue recognition engine automates deferred revenue amortization schedules for multi-year subscription contracts under ASC 606 and IFRS 15.
- The cash flow forecasting dashboard models 13-week liquidity projections using open receivables, scheduled payables, and payroll commitments.
- Accounts receivable dunning workflows support customizable escalation cadences and automated payment link generation based on customer risk scores.
- The general ledger journal entry bulk uploader validates balanced debit and credit totals and active account codes before posting.
- The month-end close checklist tracks sub-ledger lock dependencies across accounts receivable, accounts payable, and fixed assets, with automated sign-off alerts.
- A duplicate ACH batch submission issue was fixed for cases where a treasury approver selected Submit twice during slow gateway responses.
- Audit trail exports may truncate user approval timestamps for journal entries exceeding 200 line items.

<!-- KB-10 -->
## Customer Support Module 26.12
Source: `consolidcomplete.html`, Northwind Customer Support Module 26.12 Release Notes.
- AI-assisted ticket routing classifies incoming customer emails by urgency and assigns them to tier-1 or tier-2 queues.
- Agents can merge live chat, email, and phone logs from the same customer into one conversation timeline.
- Support administrators can enable a self-service Knowledge Base widget in Portal Settings.
- Incoming chat transcripts include sentiment indicators that flag frustrated customers for priority supervisor escalation.
- The SLA countdown timer pauses when a ticket is set to Awaiting Customer Response and resumes when the customer replies.
- Canned response templates support customer variables such as account tier, open order ID, and regional support hours.
- Support administrators can configure a delay for CSAT surveys in Notification Settings.
- Agent collision detection shows a live banner when two agents open or type in the same ticket.
- Automatic language detection and inline machine translation are available for 25 supported languages.
- Fixed issues include inline screenshots failing to render in desktop email clients, duplicate webhook notifications after ticket reassignment, and Escalated Tickets dashboard pagination when viewing more than 500 open records.

<!-- KB-11 -->
## Supply Chain Module 26.12
Source: `consolidcomplete.html`, Northwind Supply Chain Module 26.12 Release Notes.
- Carrier exception alerts notify logistics coordinators about customs delays or missed hub scans.
- Vendor SLA scorecards track on-time delivery rates, ASN accuracy, and defect claims.
- The purchase order discrepancy resolver highlights quantity and unit-price mismatches between ASN manifests and warehouse receiving logs.
- HS code validation flags missing commercial invoice fields and tariff mismatches before cross-border dispatch. Enable HS Code Pre-Check in Compliance Settings.
- Demand forecasting supports promotional lift overrides and regional holiday calendars.
- Warehouse operators can generate RMA and reverse-logistics labels from damaged-goods claims. Configure default carrier return accounts in Warehouse Settings.
- Safety stock threshold alerts factor in regional transit lead times and seasonal demand spikes. Review lead-time buffers in Inventory Rules.
- Bulk CSV imports for freight rate cards validate currency codes and weight brackets.
- Lot traceability search resolves backward and forward batch genealogy in under 3 seconds.
- The demurrage and detention estimator calculates daily container storage penalties 48 hours before free-time expiration. Configure carrier free-time thresholds in Freight Rules.
- A currency-conversion rounding issue on multi-leg air freight invoices billed in EUR and settled in USD was fixed.
- Duplicate carrier webhook status updates and several shipment, EDI, and inventory allocation issues were fixed.
- Automated carbon footprint calculation is available per shipment leg for Scope 3 emissions tracking across ocean, air, and road carriers.
- Dead-stock ageing reports exclude quarantined inventory held in bonded storage locations.
