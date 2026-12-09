# Datasheet: Set up low-stock reordering in Northwind Supply Chain

Version: 1.0
Last updated: [MISSING INFO - NEED HUMAN]

## Overview

Northwind Supply Chain supports per-SKU reorder thresholds and bulk CSV imports. [KB-03]

## Features

- Open Inventory > Warehouse Rules and set a minimum reorder threshold for each SKU. [KB-03]
- For bulk imports, upload a CSV file no larger than 5 MB with the required columns. [KB-03]
- Route purchase orders above $10,000 to a Finance Manager for approval. [KB-03]
- Send approved purchase orders to the configured vendor EDI endpoint. [KB-03]

## Requirements

- For a bulk import, prepare a CSV with sku_id, min_qty, and supplier_code columns. [KB-03]

## Limits

- A bulk upload larger than 5 MB returns 413 Payload Too Large. [KB-03]

## Pricing and ordering

Pricing, packaging, and ordering: [MISSING INFO - NEED HUMAN]

<!-- approved=true -->
