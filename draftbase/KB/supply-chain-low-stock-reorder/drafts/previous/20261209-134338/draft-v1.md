[00:00:04] Speaker 1 (PM): Okay, um, let's record a quick walkthrough of the new low-stock reorder trigger in AcmeCloud Supply Chain.
[00:00:12] Speaker 2 (Eng): Yeah, sure. So, basically, warehouse managers used to manually check SKU thresholds every morning, which was super tedious.
[00:00:21] Speaker 1 (PM): Right. Now, if you go to Inventory > Warehouse Rules, you can set an automated reorder threshold per SKU.
[00:00:30] Speaker 2 (Eng): Exact same thing for bulk imports—you just upload a CSV with columns `sku_id`, `min_qty`, and `supplier_code`. Make sure the file is under 5 MB or it throws a 413 error.
[00:00:42] Speaker 1 (PM): Oh, and don't forget to mention that auto-purchase orders require Finance Manager approval if the order total exceeds $10,000.
[00:00:51] Speaker 2 (Eng): Yep, and once approved, the PO is sent straight to the vendor EDI endpoint. That's pretty much it!demo

<!-- approved=true -->
