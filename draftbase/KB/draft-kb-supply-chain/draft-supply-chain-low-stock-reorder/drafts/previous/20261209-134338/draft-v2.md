# Review Northwind Supply Chain low-stock reordering

Version: 1.0
Last updated: 2026-12-09

## Overview

Northwind Supply Chain supports per-SKU reorder thresholds and bulk CSV imports. [KB-03]


## Prerequisites

- For a bulk import, prepare a CSV with sku_id, min_qty, and supplier_code columns. [KB-03]


## Steps

1. Open Inventory > Warehouse Rules and set a minimum reorder threshold for each SKU. [KB-03]

2. For bulk imports, upload a CSV file no larger than 5 MB with the required columns. [KB-03]

3. Route purchase orders above $10,000 to a Finance Manager for approval. [KB-03]

4. Send approved purchase orders to the configured vendor EDI endpoint. [KB-03]


## Example

A purchase order at or below $10,000 releases automatically. [KB-03]


## Troubleshooting

A bulk upload larger than 5 MB returns 413 Payload Too Large. [KB-03]

<!-- approved=true -->
