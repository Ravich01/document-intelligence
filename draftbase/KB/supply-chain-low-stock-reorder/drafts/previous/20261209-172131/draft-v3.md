# Set up low-stock reordering in Northwind Supply Chain

Version: [MISSING INFO - NEED HUMAN]
Last updated: [MISSING INFO - NEED HUMAN]

## Overview

You set a minimum reorder threshold for SKUs in Northwind Supply Chain, either one SKU at a time or in bulk. This supports automated low-stock reordering.

## Prerequisites

- You are a warehouse manager. [C:product-access#4]
- For bulk setup, a CSV file that is 5 MB or smaller, with the columns `sku_id`, `min_qty`, and `supplier_code`. [C:product-access#4]
- A Finance Manager available to approve automated purchase orders (POs) over $10,000. [C:product-access#4]

## Steps

1. Go to `Inventory > Warehouse Rules`. [C:product-access#4]

**Path A: Set a threshold for one SKU**

2. Set a minimum reorder threshold for the SKU directly in Warehouse Rules. [C:product-access#4]
   - Threshold field name and location: [MISSING INFO - NEED HUMAN]

**Path B: Set thresholds in bulk**

3. For bulk setup, prepare one CSV file that meets the CSV prerequisite. [C:product-access#4]
4. [MISSING INFO - NEED HUMAN] (The UI label and location of the CSV upload control are not in the retrieved chunks.)

**Both paths: Approve high-value POs**

5. If an automated PO total exceeds $10,000, ask a Finance Manager to approve it. [C:product-access#4]

**Note:** An automated PO with a total at or below $10,000 releases automatically. Approved POs transmit to the configured vendor EDI endpoint. [C:product-access#4]

## Example

You are a warehouse manager who needs thresholds for many SKUs. You go to `Inventory > Warehouse Rules` and prepare one CSV file with the header row `sku_id,min_qty,supplier_code`. [C:product-access#4]

[MISSING INFO - NEED HUMAN] (Sample SKU rows and the CSV submission procedure are not in the retrieved chunks. See Step 4.)

A resulting automated PO totals more than $10,000, so a Finance Manager approves it before release. [C:product-access#4]

## Troubleshooting

- **Your CSV file returns HTTP `413 Payload Too Large`:** The file is larger than 5 MB. Reduce the file to 5 MB or smaller and submit it again. [C:product-access#4]
- **An automated PO totals more than $10,000:** It requires Finance Manager approval before release. Ask a Finance Manager to approve it. [C:product-access#4]
<!-- approved=true -->
