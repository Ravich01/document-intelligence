# Escalate a Northwind Support Hub ticket

Version: 1.0
Last updated: 2026-12-09

## Overview

An active Enterprise SLA tier is required to escalate a ticket to Tier 2 Engineering.

## Prerequisites

- Confirm that the customer has an active Enterprise SLA tier.

## Steps

1. Sign in to the Northwind Agent Console.

2. Open the Ticket Queue and select the red flame icon next to the target ticket ID.

3. Select Tier 2 Engineering from the escalation menu, then select Submit.

4. Send canned response template ESC-99 after submission.

## Example

Escalate an Enterprise-tier ticket and send template ESC-99.

## Troubleshooting

Standard and Pro tiers do not create a Tier 2 queue item when escalation is attempted.

---

# Product Strategy Update: Northwind Support Hub v8.5 Pivot (Internal PMM & Docs Input)

**Source Type:** Product Leadership & PMM Strategy Sync  
**Module:** Northwind Support Hub (v8.5 Preview)  
**Status:** Approved Product Change — Update Positioning, Messaging House & User Docs  

---

## 1. What Changed in the Product

Previously (v8.4), Northwind Support Hub was positioned as a structured **manual escalation workflow** for **Enterprise** SLA accounts—requiring Tier 1 agents to triage tickets in `Agent Console > Ticket Queue`, select the red flame icon, route tickets to `Tier 2 Engineering`, and manually send canned template `ESC-99`.

Starting in **v8.5**, we are replacing manual Tier 1 triage with **Autonomous Resolution Agents** and expanding access beyond Enterprise:
- **Tier Expansion:** Automated triage and self-service deflection are now included in **both Pro and Enterprise** tiers (retiring the Enterprise-only gate for routine escalations).
- **Autonomous Deflection First:** Incoming portal and chat issues are automatically diagnosed against verified `[KB-XX]` product runbooks before reaching a human queue—resolving **65% of routine configuration and API errors** without Tier 1 agent intervention.
- **One-Click Diagnostic Bundles:** When an issue still requires `Tier 2 Engineering`, Northwind Support Hub automatically attaches live environment logs and reproduction steps to the escalation payload, retiring manual canned response `ESC-99` in favor of live status tracking.
- **Target Buyer Shift:** Primary buyer shifts from **Tier 1 Support Team Leads** (focused on manual queue routing) to **VP of Customer Experience & Head of Support Operations** (focused on ticket deflection, MTTR reduction, and scaling support without adding headcount).

## 2. Raw PMM Notes (Needs Cleanup & Re-Positioning)

- Note to PMM: Stop calling Northwind Support Hub an "escalation routing tool for Enterprise teams." That pigeonholes us as a basic ticketing add-on!
- We are now competing directly with AI-first support platforms by preventing tickets from ever hitting Tier 2.
- [TODO: Update `product-facts.md` chunk `[KB-02]` to reflect Pro + Enterprise availability and retirement of `ESC-99` before running the final validator.]

<!-- approved=true -->
