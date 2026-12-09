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
