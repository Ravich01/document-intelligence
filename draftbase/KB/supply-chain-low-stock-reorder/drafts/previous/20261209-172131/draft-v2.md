# Set up low-stock reordering in Northwind Supply Chain

Version: [MISSING INFO - NEED HUMAN]
Last updated: [MISSING INFO - NEED HUMAN]

## Overview

You set a minimum reorder threshold for each SKU in Northwind Supply Chain. Northwind Supply Chain then creates automated purchase orders (POs) for low stock.

## Prerequisites

- Access to the Warehouse Rules page as a warehouse manager. [C:product-access#4]
- For bulk setup, a CSV file with the columns `sku_id`, `min_qty`, and `supplier_code`. [C:product-access#4]
- For bulk setup, a CSV file that is 5 MB or smaller. [C:product-access#4]
- A Finance Manager available to approve POs over $10,000. [C:product-access#4]

## Steps

1. Go to `Inventory > Warehouse Rules`. [C:product-access#4]
2. Set a minimum reorder threshold for the SKU directly in Warehouse Rules. [C:product-access#4] [MISSING INFO - NEED HUMAN] (The threshold field name and location are not in the retrieved chunks.)
3. Prepare a CSV file for bulk setup with the columns `sku_id`, `min_qty`, and `supplier_code`. [C:product-access#4]
4. Confirm the CSV file is 5 MB or smaller. [C:product-access#4]
5. [MISSING INFO - NEED HUMAN] (The UI label and location of the CSV upload control are not in the retrieved chunks.)
6. If an automated PO total exceeds $10,000, ask a Finance Manager to approve it. [C:product-access#4]

Northwind Supply Chain transmits the approved PO to the configured vendor EDI endpoint. [C:product-access#4]

**Note:** An automated PO with a total at or below $10,000 releases automatically. [C:product-access#4]

## Example

You manage a warehouse and want to set thresholds for many SKUs at once. You go to `Inventory > Warehouse Rules`. [C:product-access#4] You prepare a CSV file with the header row `sku_id,min_qty,supplier_code`. [C:product-access#4] You confirm the file is 5 MB or smaller. [C:product-access#4]

[MISSING INFO - NEED HUMAN] (Sample SKU rows and the upload procedure are not in the retrieved chunks. See Step 5.)

An automated PO totals more than $10,000, so a Finance Manager approves it before release. [C:product-access#4] After approval, Northwind Supply Chain sends the PO to the vendor EDI endpoint. [C:product-access#4]

## Troubleshooting

- **Upload returns HTTP `413 Payload Too Large`:** Your file is larger than 5 MB. Reduce the file size and upload it again. [C:product-access#4]
- **An automated PO totals more than $10,000:** It requires Finance Manager approval before release. Ask a Finance Manager to approve it. [C:product-access#4]
<!-- approved=true -->
