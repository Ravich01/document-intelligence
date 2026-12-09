# Set up low-stock reordering in Northwind Supply Chain

Version: [MISSING INFO - NEED HUMAN]
Last updated: [MISSING INFO - NEED HUMAN]

## Overview

You set a minimum reorder threshold for each SKU in Northwind Supply Chain. Northwind Supply Chain then creates automated purchase orders (POs) for low stock.

## Prerequisites

- Access to the Warehouse Rules page as a warehouse manager.
- For bulk setup, a CSV file with the columns `sku_id`, `min_qty`, and `supplier_code`.
- A Finance Manager available to approve POs over $10,000.

## Steps

1. Go to `Inventory > Warehouse Rules`. [C:product-access#4]
2. Set a minimum reorder threshold for a single SKU. [C:product-access#4]
3. Prepare a CSV file for bulk setup with the columns `sku_id`, `min_qty`, and `supplier_code`. [C:product-access#4]
4. Keep the CSV file at 5 MB or smaller. [C:product-access#4]
5. [MISSING INFO - NEED HUMAN] (The UI label and location of the CSV upload control are not in the retrieved chunks.)
6. Ask a Finance Manager to approve any automated PO with a total over $10,000. [C:product-access#4]
7. Wait for the approved PO to transmit to the configured vendor EDI endpoint. [C:product-access#4]

## Example

You manage a warehouse and want to set thresholds for many SKUs at once.

1. You go to `Inventory > Warehouse Rules`.
2. You prepare a CSV file with the header row `sku_id,min_qty,supplier_code`.
3. You confirm the file is 5 MB or smaller.
4. [MISSING INFO - NEED HUMAN] (Sample SKU rows and upload steps are not in the retrieved chunks.)
5. An automated PO totals more than $10,000, so a Finance Manager must approve it.
6. After approval, the PO goes to the vendor EDI endpoint.

## Troubleshooting

- **Upload returns HTTP `413 Payload Too Large`:** Your file is larger than 5 MB. Reduce the file size and upload it again. [C:product-access#4]
- **A PO does not release:** Its total is over $10,000. A Finance Manager must approve it before release. [C:product-access#4]
- **A PO totals $10,000 or less:** It releases automatically. No approval is needed. [C:product-access#4]
<!-- approved=true -->
