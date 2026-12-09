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
