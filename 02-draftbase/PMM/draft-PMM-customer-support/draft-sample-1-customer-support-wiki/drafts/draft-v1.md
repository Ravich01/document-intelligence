# Customer Support Ticket Escalation - Wiki Dump (DRAFT)

Last edited: Oct 2026 | Status: Needs cleanup

When a customer raises a high-priority ticket in AcmeCloud Support Hub, the ticket needs to be triaged by Tier 1 agents immediately. Our revolutionary AI routing engine automatically tags incoming emails, chat messages, and portal submissions.

To escalate a ticket:
- First login to the AcmeCloud Agent Console.
- Open the ticket queue and click on the red flame icon next to the ticket ID.
- Select "Tier 2 Engineering" from the dropdown menu and hit Submit.
- Note: Make sure the customer's SLA tier is Enterprise before escalating, otherwise the escalation will fail silently! (We should probably mention Enterprise license is required before step 1).
- Agents should utilize the canned response template `ESC-99` to notify the user. Once submitted, the ticket status is changed to Escalated by the system.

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



- [TODO: Customer Support release facts live in the KB-10 chunk of `product-facts.md`, not KB-02 (which covers Forgot password). Before the final validator runs, (1) add a sourced metric for the 65% deflection figure to KB-10, or remove the figure; the figure is not in `product-facts.md` today. (2) Add Pro + Enterprise availability and the retirement of the ESC-99 canned response to KB-10, once confirmed by product.]

<!-- approved=true -->
