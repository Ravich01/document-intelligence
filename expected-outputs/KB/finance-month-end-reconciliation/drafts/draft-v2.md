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
4. Run the 3-way match to compare the approved PO, the GRN, and the vendor invoice. [C:product-access#6] [MISSING INFO - NEED HUMAN] The UI label of the control that starts the match.
5. Review the results. The system auto-approves variances up to 2% or $50, whichever is lower. [C:product-access#6]
6. Ask a user with the `Finance_Controller` role to review and approve each variance that exceeds $50. [C:product-access#6]
7. [MISSING IN

# Review Northwind Finance invoice reconciliation

Version: 1.0
Last updated: 2026-12-09

## Overview

Use the reconciliation queue to compare approved purchase orders, goods receipt notes, and vendor invoices for a billing period. [KB-05]

## Prerequisites

- Select a billing period and filter the reconciliation queue for Unmatched records. [KB-05]

## Steps

1. Open Finance > Accounts Payable > Reconciliation Queue. [KB-05]

2. Filter by Unmatched and select the billing period. [KB-05]

3. Compare the approved purchase order, Goods Receipt Note, and Vendor Invoice for the selected period. [KB-05]

4. Apply the variance rule: up to 2% or $50 (whichever is lower) is auto-approved; variances above $50 require Finance_Controller approval. [KB-05]

5. Export the final reconciliation audit log as CSV or PDF. [KB-05]

## Example

Export the final audit log as CSV or PDF after reviewing the reconciliation results. [KB-05]

## Troubleshooting

A variance above $50 requires manual review and approval by a user with the Finance_Controller role. [KB-05]

<!-- approved=true -->
