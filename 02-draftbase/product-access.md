# Northwind App v8.4 — Verified Product Facts (Ground Truth)

## [KB-01] Platform Overview & Release Baseline
- **Product Name:** Northwind App (formerly AcmeCloud; all legacy AcmeCloud product names are retired).
- **Current Release:** Version 8.4 (October 2026).
- **Modules Covered:** Support Hub, Supply Chain, Retail POS Sync, Finance, and Admin Center.
- **Deprecated Export Formats:** Legacy `.xls` exports were removed in v8.4 across all modules; only `.csv` and `.pdf` are supported.

## [KB-02] Customer Support Module (Northwind Support Hub)
- **Prerequisite:** An active **Enterprise** SLA tier license is required to escalate tickets. Attempting escalation on Standard or Pro tiers fails silently without creating a Tier 2 queue item.
- **Navigation Path:** `Agent Console > Ticket Queue`.
- **Escalation Workflow:**
  1. Sign in to the Northwind Agent Console.
  2. Open the Ticket Queue and select the red flame icon next to the target ticket ID.
  3. Select `Tier 2 Engineering` from the escalation dropdown menu and select **Submit**.
- **Customer Notification:** Agents must send canned response template `ESC-99` after submission.
- **System State:** Upon successful submission, the ticket status changes automatically to `Escalated`.

## [KB-03] Supply Chain Module (Automated Low-Stock Reordering)
- **Navigation Path:** `Inventory > Warehouse Rules`.
- **Single-SKU Configuration:** Warehouse managers set a minimum reorder threshold per SKU directly in Warehouse Rules.
- **Bulk CSV Import Rules:**
  - Maximum file size: **5 MB** (uploads exceeding 5 MB return HTTP `413 Payload Too Large`).
  - Required CSV columns: `sku_id`, `min_qty`, and `supplier_code`.
- **Approval Gate:** Automated purchase orders (POs) with a total value exceeding **$10,000** require manual approval from a **Finance Manager** before release. POs at or below $10,000 release automatically.
- **Vendor Transmission:** Approved POs transmit directly to the configured vendor EDI endpoint.

## [KB-04] Retail Module (Northwind Retail POS Sync)
- **Inventory Sync Latency:** Barcode scans at brick-and-mortar registers update online storefront inventory counts within **2 seconds**.
- **Curbside Pickup Routing:** Online curbside orders route automatically to the nearest store location with available stock.
- **Supported Associate Devices:** iPad tablets running **iOS 16 or later** and Android tablets running **Android 13 or later**.
- **Offline Mode:** When store Wi-Fi disconnects, the POS app queues sales transactions locally and syncs them automatically once network connectivity returns.

## [KB-05] Finance Module (Month-End 3-Way Invoice Reconciliation)
- **Navigation Path:** `Finance > Accounts Payable > Reconciliation Queue`.
- **3-Way Match Inputs:** Compares the approved Purchase Order (PO), Goods Receipt Note (GRN), and Vendor Invoice for a selected billing period filtered by status `Unmatched`.
- **Variance Approval Thresholds:**
  - Variances up to **2% or $50 (whichever is lower)** are auto-approved by the system.
  - Variances exceeding **$50** require manual review and approval by a user with the `Finance_Controller` role.
- **Audit Export:** Final reconciliation audit logs export in **CSV** or **PDF** format only.

## [KB-06] Admin Center (SAML 2.0 SSO & Role Mapping)
- **Prerequisite:** Requires **Organization Owner** permissions.
- **Navigation Path:** `Settings > Security > Single Sign-On`.
- **Supported Identity Providers (IdPs):** Okta, Microsoft Entra ID, and Google Workspace.
- **Configuration Steps:**
  1. Paste the IdP SAML 2.0 Metadata URL into Northwind Admin Center.
  2. Download the Northwind Service Provider (SP) certificate and upload it to the IdP.
  3. Test authentication using a **non-admin test account** before enforcing SSO organization-wide to prevent administrator lockout.
- **Supported RBAC Roles:** `Support_Agent`, `Supply_Planner`, `Store_Manager`, and `Finance_Controller`. Role mapping changes take effect on the user's next sign-in.
<!-- approved=true -->
