# Reconcile vendor invoices at month-end

Version: [MISSING INFO - NEED HUMAN]
Last updated: [MISSING INFO - NEED HUMAN]

## Overview

You reconcile vendor invoices against approved purchase orders (POs) in Northwind Finance before you close the monthly ledger. You run a 3-way match, handle variances, and export the audit log.

## Prerequisites

- Access to **Finance > Accounts Payable > Reconciliation Queue**. [C:product-access#6]
- An approved PO, a Goods Receipt Note (GRN), and a vendor invoice for the billing period you select. [C:product-access#6]
- A user with the `Finance_Controller` role to review and approve variances that exceed $50. [C:product-access#6]
- [MISSING INFO - NEED HUMAN] The role or permission you need to run the 3-way match and export the audit log.

## Steps

1. Navigate to **Finance > Accounts Payable > Reconciliation Queue**. [C:product-access#6]
2. Filter the queue by status **Unmatched**. [C:product-access#6]
3. Select the billing period. [C:product-access#6]
4. Run the 3-way match to compare the approved PO, the GRN, and the vendor invoice. [C:product-access#6]
   [MISSING INFO - NEED HUMAN] The UI label of the control that starts the match.
5. Review the results. The system auto-approves variances up to 2% or $50, whichever is lower. [C:product-access#6]
   [MISSING INFO - NEED HUMAN] The outcome for a variance that is above the auto-approval limit but does not exceed $50.
6. Ask a user with the `Finance_Controller` role to review and approve each variance that exceeds $50. [C:product-access#6] [C:product-access#7]
7. Export the final reconciliation audit sign in CSV or PDF format. [C:product-access#6]
   [MISSING INFO - NEED HUMAN] The UI path and control for exporting the audit log.

## Example

[MISSING INFO - NEED HUMAN] A concrete walkthrough with real values (for example, a sample PO, GRN, invoice, and variance amount). The retrieved chunks do not include one.

## Troubleshooting

- The audit log exports only in CSV or PDF format. [C:product-access#6]
- Variances that exceed $50 stay unapproved until a user with the `Finance_Controller` role reviews and approves them. [C:product-access#6]
- If a role mapping change does not apply, the user must sign in again. Role mapping changes take effect at the user's next sign-in. [C:product-access#7]
- Known issue: an audit trail export may truncate user approval timestamps for journal entries that exceed 200 line items. [C:product-facts#10]

# Review Northwind Finance invoice reconciliation

Version: 1.0
Last updated: 2026-12-09

## Overview

Use the reconciliation queue to compare approved purchase orders, goods receipt notes, and vendor invoices for a billing period.

## Prerequisites

- Select a billing period and filter the reconciliation queue for Unmatched records.

## Steps

1. Open Finance > Accounts Payable > Reconciliation Queue.

2. Filter by Unmatched and select the billing period.

3. Compare the approved purchase order, Goods Receipt Note, and Vendor Invoice for the selected period.

4. Apply the variance rule: up to 2% or $50 (whichever is lower) is auto-approved; variances above $50 require Finance_Controller approval.

5. Export the final reconciliation audit log as CSV or PDF.

## Example

Export the final audit log as CSV or PDF after reviewing the reconciliation results.

## Troubleshooting

A variance above $50 requires manual review and approval by a user with the Finance_Controller role.

<!-- approved=true -->
