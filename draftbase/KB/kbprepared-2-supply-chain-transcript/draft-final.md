# Review Northwind Supply Chain low-stock reordering

Version: 1.0
Last updated: 2026-12-09

## Overview

Northwind Supply Chain supports per-SKU reorder thresholds and bulk CSV imports.


## Prerequisites

- For a bulk import, prepare a CSV with sku_id, min_qty, and supplier_code columns.


## Steps

1. Open Inventory > Warehouse Rules and set a minimum reorder threshold for each SKU.

2. For bulk imports, upload a CSV file no larger than 5 MB with the required columns.

3. Route purchase orders above $10,000 to a Finance Manager for approval.

4. Send approved purchase orders to the configured vendor EDI endpoint.


## Example

A purchase order at or below $10,000 releases automatically.


## Troubleshooting

A bulk upload larger than 5 MB returns 413 Payload Too Large.

<!-- approved=true -->
