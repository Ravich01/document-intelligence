# Escalate a support ticket to Tier 2 Engineering

Version: 8.4
Last updated: [MISSING INFO - NEED HUMAN]

## Overview

You escalate a high-priority ticket from the Ticket Queue to Tier 2 Engineering in the Northwind Support Hub. You then notify the customer with a canned response.

## Prerequisites

- An active Enterprise SLA tier license. [C:product-access#3]
- Access to the Northwind Agent Console. [C:product-access#3]
- A customer whose SLA tier is Enterprise. [C:product-access#3]

## Steps

1. Confirm that the customer's SLA tier is Enterprise. [C:product-access#3]
2. Sign in to the Northwind Agent Console. [C:product-access#3]
3. Open the Ticket Queue (`Agent Console > Ticket Queue`). [C:product-access#3]
4. Select the red flame icon next to the target ticket ID. [C:product-access#3]
5. Select `Tier 2 Engineering` from the escalation dropdown menu. [C:product-access#3]
6. Select **Submit**. [C:product-access#3]
7. Send the canned response template `ESC-99` to the customer. [C:product-access#3]
8. Check that the ticket status shows `Escalated`. [C:product-access#3]

## Example

You are a Support agent with a high-priority ticket from an Enterprise SLA customer.

1. You confirm the customer's SLA tier is Enterprise.
2. You sign in to the Northwind Agent Console and open the Ticket Queue.
3. You select the red flame icon next to the ticket ID.
4. You select `Tier 2 Engineering` from the dropdown menu and select **Submit**.
5. You send the `ESC-99` canned response to the customer.
6. The system changes the ticket status to `Escalated`.

Example ticket ID: [MISSING INFO - NEED HUMAN]

## Troubleshooting

- **Escalation fails with no error message.** Escalation on Standard or Pro SLA tiers fails silently. It does not create a Tier 2 queue item. Confirm the customer has an Enterprise SLA tier before you start. [C:product-access#3]
- **Ticket does not show `Escalated`.** The system sets this status only after a successful submission. Check the customer's SLA tier. [C:product-access#3]
- **Steps to resolve a tier mismatch.** [MISSING INFO - NEED HUMAN]

# Customer Support Ticket Escalation - Wiki Dump (DRAFT)

Last edited: Oct 2026 | Status: Needs cleanup

When a customer raises a high-priority ticket in AcmeCloud Support Hub, the ticket needs to be triaged by Tier 1 agents immediately. Our revolutionary AI routing engine automatically tags incoming emails, chat messages, and portal submissions.

To escalate a ticket:

* First login to the AcmeCloud Agent Console.
* Open the ticket queue and click on the red flame icon next to the ticket ID.
* Select "Tier 2 Engineering" from the dropdown menu and hit Submit.
* Note: Make sure the customer's SLA tier is Enterprise before escalating; otherwise the escalation will fail silently! (We should probably mention Enterprise license is required before step 1).
* Agents should utilize the canned response template `ESC-99` to notify the user. Once submitted, the ticket status is changed to Escalated by the system.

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
