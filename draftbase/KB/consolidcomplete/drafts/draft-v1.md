Admin Staff | What's New | Added dark mode option in admin system settings | None
Admin Staff | What's New | Automated employee onboarding and offboarding workflows provision SSO accounts, assign module licenses, and revoke API tokens based on HR directory status changes | Connect HRIS directory sync in Identity Settings
Admin Staff | What's New | Visitor management and desk-booking portal lets office coordinators issue temporary building badges and track daily workspace occupancy | None
Admin Staff | Improvements | Faster sign in on slow networks | None
Admin Staff | Improvements | Dashboard loads 40% faster for large teams | None
Admin Staff | Improvements | Improved search relevance | None
Admin Staff | Improvements | Centralized audit log viewer supports filtering user sign in events, permission escalations, and configuration edits by IP address and date range | None
Admin Staff | Improvements | Bulk user import wizard validates email uniqueness, department codes, and manager hierarchies before creating staff profiles | None
Admin Staff | Improvements | Automated license utilization alerts notify department heads when inactive user seats exceed 30 days so unused licenses can be reclaimed | Set inactivity threshold in License Management
Admin Staff | Improvements | Facility maintenance ticketing routes IT hardware, HVAC, and office supply requests to designated vendor queues with SLA tracking | None
Admin Staff | Fixed Issues | Fixed dashboard not saving preferences | None
Admin Staff | Fixed Issues | Fixed an issue where SAML 2.0 single sign-on sessions expired prematurely when users switched between sub-modules in separate browser tabs | None
Admin Staff | Fixed Issues | Resolved CSV export formatting errors that dropped leading zeros from employee badge IDs and cost-center codes | None
Admin Staff | Fixed Issues | Fixed custom email notification templates reverting to default branding after system maintenance updates | None
Admin Staff | Known Issues | Notifications may arrive up to 5 minutes late on Android | Check notification settings after update
Retail | Breaking Changes | Removed legacy v1 export API; use the v2 export endpoint instead | Migrate to v2 export endpoint before upgrading
Retail | What's New | Added scheduled exports | None
Retail | Improvements | Sign in now remembers device for 30 days | None
Retail | Fixed Issues | Fixed incorrect time zone on weekly reports | None
Retail | Fixed Issues | Endless-aisle kiosk mode allows out-of-stock sizes or colors to be ordered at the register with free ship-to-home fulfillment | Enable Ship-to-Home Routing in Store Fulfillment Settings
Finance | What's New | ASC 606 and IFRS 15 revenue recognition engine automates deferred revenue amortization schedules for multi-year subscription contracts | None
Finance | What's New | Real-time cash flow forecasting dashboard models 13-week liquidity projections using open receivables, scheduled payables, and payroll commitments | None
Finance | Improvements | Accounts receivable dunning workflows allow customizable escalation cadences and automated payment link generation based on customer risk scores | None
Finance | Improvements | General ledger journal entry bulk uploader validates balanced debit and credit totals and active account codes prior to posting | None
Finance | Fixed Issues | Month-end close checklist tracks sub-ledger lock dependencies across accounts receivable, accounts payable, and fixed assets with automated sign-off alerts | None
Finance | Fixed Issues | Fixed duplicate ACH payment batch submissions when a treasury approver clicked Submit twice during slow gateway responses | None
Finance | Known Issues | Audit trail export may truncate user approval timestamps for journal entries exceeding 200 line items | None
Customer Support | What's New | AI-assisted ticket routing automatically classifies incoming customer emails by urgency and assigns them to the right tier-1 or tier-2 queue | None
Customer Support | What's New | Added multi-channel conversation merging so agents can combine live chat, email, and phone logs from the same customer into one timeline | None
Customer Support | What's New | New self-service Knowledge Base widget allows customers to search troubleshooting articles directly inside the support portal before submitting a ticket | Enable the Knowledge Base widget in Portal Settings
Customer Support | What's New | Added real-time sentiment analysis indicators on incoming chat transcripts to flag frustrated customers for priority supervisor escalation | None
Customer Support | Improvements | SLA countdown timer now pauses automatically when a ticket status is set to Awaiting Customer Response and resumes upon reply | None
Customer Support | Improvements | Canned response templates support dynamic customer variables such as account tier, open order ID, and regional support hours | None
Customer Support | Improvements | CSAT survey triggers can be configured to send after a custom delay window rather than immediately upon ticket closure | Configure the CSAT delay timer in Notification Settings
Customer Support | Improvements | Agent collision detection displays a live banner when two agents open or type in the same customer ticket simultaneously | None
Customer Support | Improvements | Added automatic language detection and inline machine translation for incoming customer chat and email messages across 25 supported languages | None
Customer Support | Fixed Issues | Fixed an issue where inline screenshots pasted into ticket replies failed to render for customers using desktop email clients | None
Customer Support | Fixed Issues | Resolved duplicate webhook notifications triggered when a support supervisor reassigned a ticket across regional queues | None
Customer Support | Fixed Issues | Fixed filter pagination on the Escalated Tickets dashboard when viewing more than 500 open records | None
Supply Chain | What's New | Real-time carrier exception alerts notify logistics coordinators when a shipment is delayed at customs or misses a scheduled hub scan | None
Supply Chain | What's New | Added vendor SLA scorecard view to track on-time delivery rates, ASN accuracy, and defect claims across suppliers | None
Supply Chain | What's New | Purchase order discrepancy resolver highlights quantity and unit-price mismatches between ASN manifests and warehouse receiving logs | None
Supply Chain | What's New | Automated customs HS code validation flags missing commercial invoice fields and tariff mismatches before cross-border dispatch | Enable HS Code Pre-Check in Compliance Settings
Supply Chain | What's New | Demand forecasting engine incorporates promotional lift overrides and regional holiday calendars for SKU replenishment runs | None
Supply Chain | Improvements | Automated RMA and reverse-logistics label generation allows warehouse teams to issue return shipping labels directly from a damaged-goods claim | Configure default carrier return accounts in Warehouse Settings
Supply Chain | Improvements | Safety stock threshold alerts now factor in regional transit lead times and seasonal demand spikes | Review and update lead-time buffers in Inventory Rules
Supply Chain | Improvements | Bulk CSV import for freight rate cards validates currency codes and weight brackets before committing updates | None
Supply Chain | Improvements | Lot traceability search now resolves backward and forward batch genealogy across raw materials, sub-assemblies, and finished goods in under 3 seconds | None
Supply Chain | Improvements | Demurrage and detention cost estimator calculates daily container storage penalties 48 hours prior to free-time expiration | Configure carrier free-time thresholds in Freight Rules
Supply Chain | Improvements | Resolved currency conversion rounding errors on multi-leg air freight invoices billed in EUR and settled in USD | None
Supply Chain | Improvements | Fixed duplicate carrier webhook status updates that caused delivered pallets to revert to In Transit on the Control Tower map | None
Supply Chain | Improvements | Added automated carbon footprint calculation per shipment leg to track Scope 3 emissions across ocean, air, and road carriers | None
Supply Chain | Fixed Issues | Fixed an issue where split shipments across multiple containers showed partial fulfillment as closed in the vendor portal | None
Supply Chain | Fixed Issues | Resolved EDI 856 parsing failures when supplier tracking numbers contained alphanumeric prefixes | None
Supply Chain | Fixed Issues | Fixed inventory allocation locks that remained active after a backordered transfer request was canceled | None
Supply Chain | Fixed Issues | Fixed unit-of-measure conversion mismatches when supplier Advance Shipping Notices listed cartons instead of individual eaches | None
Supply Chain | Known Issues | Dead-stock ageing reports excluding quarantined inventory held in bonded storage locations | None

<!-- approved=true -->
