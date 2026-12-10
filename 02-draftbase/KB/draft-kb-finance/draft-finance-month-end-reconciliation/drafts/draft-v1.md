# Reconcile vendor invoices at month-end

Version: [MISSING INFO - NEED HUMAN]
Last updated: [MISSING INFO - NEED HUMAN]

## Overview

You reconcile vendor invoices against approved purchase orders (POs) in Northwind Finance before you close the monthly ledger. You run a 3-way match, handle variances, and export the audit log.

## Prerequisites

- Access to the Finance module in Northwind Finance.
- Approved POs, Goods Receipt Notes (GRNs), and vendor invoices for the billing period.
- A user with the `Finance_Controller` role for any variance above $50.

## Steps

1. Navigate to **Finance > Accounts Payable > Reconciliation Queue**. [C:product-access#6]
2. Filter the queue by status **Unmatched**. [C:product-access#6]
3. Select the billing period. [C:product-access#6]
4. Select **Run 3-Way Match** to compare the PO, the GRN, and the vendor invoice. [C:product-access#6]
5. Review the results. The system auto-approves variances up to 2% or $50, whichever is lower. [C:product-access#6]
6. Ask a user with the `Finance_Controller` role to review and approve each variance above $50. [C:product-access#6]
7. [MISSING INFO - NEED HUMAN] Steps for approving a variance in the approval modal, including a screenshot of the modal.
8. Export the final reconciliation audit log as CSV or PDF. [C:product-access#6]

## Example

You are closing the March billing period.

1. You open **Finance > Accounts Payable > Reconciliation Queue**.
2. You filter by status **Unmatched** and select March.
3. You select **Run 3-Way Match**. The system compares each PO, GRN, and vendor invoice.
4. One invoice for $1,000 differs from its PO by $15. The system auto-approves it.
5. Another invoice differs from its PO by $60. The system does not auto-approve it, so a Controller with the `Finance_Controller` role reviews it.
6. After all variances are resolved, you export the audit log as a PDF for tax compliance.

## Troubleshooting

- **A variance is not auto-approved:** The variance is above $50. A user with the `Finance_Controller` role must review and approve it.
- **You need an `.xls` export:** Use CSV or PDF instead. Audit logs export in those two formats only. The `.xls` export is deprecated in v8.4.
- **You cannot find the approval steps:** The approval modal steps are not yet documented. See step 7.

## Month-End Invoice Reconciliation (Internal Notes)

Before closing the monthly ledger in AcmeCloud Finance, accounting clerks must reconcile vendor invoices against approved purchase orders (POs).

Process notes:

1. Navigate to Finance > Accounts Payable > Reconciliation Queue.
2. Filter by status "Unmatched" and select the billing period.
3. Click "Run 3-Way Match" to compare the PO, Goods Receipt Note (GRN), and Vendor Invoice.
4. Any variance up to 2% or $50 (whichever is lower) is auto-approved by the system. Variances above $50 must be reviewed manually by a Controller.
5. [TODO: Add screenshot of the variance approval modal here]
6. Export the final audit log in CSV or PDF format for tax compliance. Do not utilize legacy `.xls` exports as they are deprecated in v8.4.Marketinh input

## Month-End Invoice Reconciliation (Internal Notes)

Before closing the monthly ledger in AcmeCloud Finance, accounting clerks must reconcile vendor invoices against approved purchase orders (POs).

Process notes:

1. Navigate to Finance > Accounts Payable > Reconciliation Queue.
2. Filter by status "Unmatched" and select the billing period.
3. Click "Run 3-Way Match" to compare the PO, Goods Receipt Note (GRN), and Vendor Invoice.
4. Any variance up to 2% or $50 (whichever is lower) is auto-approved by the system. Variances above $50 must be reviewed manually by a Controller.
5. [TODO: Add screenshot of the variance approval modal here]
6. Export the final audit log in CSV or PDF format for tax compliance. Do not utilize legacy `.xls` exports as they are deprecated in v8.4.Marketinh input

## Month-End Invoice Reconciliation (Internal Notes)

Before closing the monthly ledger in AcmeCloud Finance, accounting clerks must reconcile vendor invoices against approved purchase orders (POs).

Process notes:

1. Navigate to Finance > Accounts Payable > Reconciliation Queue.
2. Filter by status "Unmatched" and select the billing period.
3. Click "Run 3-Way Match" to compare the PO, Goods Receipt Note (GRN), and Vendor Invoice.
4. Any variance up to 2% or $50 (whichever is lower) is auto-approved by the system. Variances above $50 must be reviewed manually by a Controller.
5. [TODO: Add screenshot of the variance approval modal here]
6. Export the final audit log in CSV or PDF format for tax compliance. Do not utilize legacy `.xls` exports as they are deprecated in v8.4.Marketinh input

## Month-End Invoice Reconciliation (Internal Notes)

Before closing the monthly ledger in AcmeCloud Finance, accounting clerks must reconcile vendor invoices against approved purchase orders (POs).

Process notes:

1. Navigate to Finance > Accounts Payable > Reconciliation Queue.
2. Filter by status "Unmatched" and select the billing period.
3. Click "Run 3-Way Match" to compare the PO, Goods Receipt Note (GRN), and Vendor Invoice.
4. Any variance up to 2% or $50 (whichever is lower) is auto-approved by the system. Variances above $50 must be reviewed manually by a Controller.
5. [TODO: Add screenshot of the variance approval modal here]
6. Export the final audit log in CSV or PDF format for tax compliance. Do not utilize legacy `.xls` exports as they are deprecated in v8.4.Marketinh input

## Month-End Invoice Reconciliation (Internal Notes)

Before closing the monthly ledger in AcmeCloud Finance, accounting clerks must reconcile vendor invoices against approved purchase orders (POs).

Process notes:

1. Navigate to Finance > Accounts Payable > Reconciliation Queue.
2. Filter by status "Unmatched" and select the billing period.
3. Click "Run 3-Way Match" to compare the PO, Goods Receipt Note (GRN), and Vendor Invoice.
4. Any variance up to 2% or $50 (whichever is lower) is auto-approved by the system. Variances above $50 must be reviewed manually by a Controller.
5. [TODO: Add screenshot of the variance approval modal here]
6. Export the final audit log in CSV or PDF format for tax compliance. Do not utilize legacy `.xls` exports as they are deprecated in v8.4.Marketinh input

## Month-End Invoice Reconciliation (Internal Notes)

Before closing the monthly ledger in AcmeCloud Finance, accounting clerks must reconcile vendor invoices against approved purchase orders (POs).

Process notes:

1. Navigate to Finance > Accounts Payable > Reconciliation Queue.
2. Filter by status "Unmatched" and select the billing period.
3. Click "Run 3-Way Match" to compare the PO, Goods Receipt Note (GRN), and Vendor Invoice.
4. Any variance up to 2% or $50 (whichever is lower) is auto-approved by the system. Variances above $50 must be reviewed manually by a Controller.
5. [TODO: Add screenshot of the variance approval modal here]
6. Export the final audit log in CSV or PDF format for tax compliance. Do not utilize legacy `.xls` exports as they are deprecated in v8.4.Marketinh input

## Month-End Invoice Reconciliation (Internal Notes)

Before closing the monthly ledger in AcmeCloud Finance, accounting clerks must reconcile vendor invoices against approved purchase orders (POs).

Process notes:

1. Navigate to Finance > Accounts Payable > Reconciliation Queue.
2. Filter by status "Unmatched" and select the billing period.
3. Click "Run 3-Way Match" to compare the PO, Goods Receipt Note (GRN), and Vendor Invoice.
4. Any variance up to 2% or $50 (whichever is lower) is auto-approved by the system. Variances above $50 must be reviewed manually by a Controller.
5. [TODO: Add screenshot of the variance approval modal here]
6. Export the final audit log in CSV or PDF format for tax compliance. Do not utilize legacy `.xls` exports as they are deprecated in v8.4.Marketinh input

## Month-End Invoice Reconciliation (Internal Notes)

Before closing the monthly ledger in AcmeCloud Finance, accounting clerks must reconcile vendor invoices against approved purchase orders (POs).

Process notes:

1. Navigate to Finance > Accounts Payable > Reconciliation Queue.
2. Filter by status "Unmatched" and select the billing period.
3. Click "Run 3-Way Match" to compare the PO, Goods Receipt Note (GRN), and Vendor Invoice.
4. Any variance up to 2% or $50 (whichever is lower) is auto-approved by the system. Variances above $50 must be reviewed manually by a Controller.
5. [TODO: Add screenshot of the variance approval modal here]
6. Export the final audit log in CSV or PDF format for tax compliance. Do not utilize legacy `.xls` exports as they are deprecated in v8.4.Marketinh input

## Month-End Invoice Reconciliation (Internal Notes)

Before closing the monthly ledger in AcmeCloud Finance, accounting clerks must reconcile vendor invoices against approved purchase orders (POs).

Process notes:

1. Navigate to Finance > Accounts Payable > Reconciliation Queue.
2. Filter by status "Unmatched" and select the billing period.
3. Click "Run 3-Way Match" to compare the PO, Goods Receipt Note (GRN), and Vendor Invoice.
4. Any variance up to 2% or $50 (whichever is lower) is auto-approved by the system. Variances above $50 must be reviewed manually by a Controller.
5. [TODO: Add screenshot of the variance approval modal here]
6. Export the final audit log in CSV or PDF format for tax compliance. Do not utilize legacy `.xls` exports as they are deprecated in v8.4.Marketinh input

<!-- approved=true -->
