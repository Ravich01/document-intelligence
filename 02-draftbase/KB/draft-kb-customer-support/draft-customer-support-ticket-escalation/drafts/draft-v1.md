# Customer Support Ticket Escalation - Wiki Dump (DRAFT)

Last edited: Oct 2026 | Status: Needs cleanup

When a customer raises a high-priority ticket in AcmeCloud Support Hub, the ticket needs to be triaged by Tier 1 agents immediately. Our revolutionary AI routing engine automatically tags incoming emails, chat messages, and portal submissions.

To escalate a ticket:

- First login to the AcmeCloud Agent Console.
- Open the ticket queue and click on the red flame icon next to the ticket ID.
- Select "Tier 2 Engineering" from the dropdown menu and hit Submit.
- Note: Make sure the customer's SLA tier is Enterprise before escalating; otherwise the escalation will fail silently! (We should probably mention Enterprise license is required before step 1).
- Agents should utilize the canned response template `ESC-99` to notify the user. Once submitted, the ticket status is changed to Escalated by the system.

# High-Priority Ticket Escalation to Tier 2 Engineering (Internal Wiki Dump)

**Last Updated:** Oct 2026 | **Owner:** Support Operations | **Status:** Unverified Draft

## Overview

In AcmeCloud Support Hub, Tier 1 support agents escalate urgent customer issues directly to Tier 2 Engineering when root-cause debugging is required.

## Escalation Steps

- First, login to the AcmeCloud Agent Console.
- Navigate to the Ticket Queue and click on the red flame icon next to the ticket ID.
- Choose `Tier 2 Engineering` from the escalation dropdown and hit Submit.
- Utilize canned response template `ESC-99` to confirm the handoff with the customer.
- Note: The customer must have an active Enterprise SLA tier license before you escalate! If an agent tries this on a Standard or Pro ticket, it fails silently with no queue item created. (Should we move this license check to Prerequisites?)
- \[TODO: Add screenshot of the red flame icon and Tier 2 Engineering dropdown\]

## Post-Escalation Behavior

- Once submitted, the ticket status is changed to `Escalated` by the system.

<!-- approved=true -->
