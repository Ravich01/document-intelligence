# Escalate a support ticket to Tier 2 Engineering

Version: 8.4 [C:product-access#2]
Last updated: [MISSING INFO - NEED HUMAN]

## Overview

You escalate a high-priority ticket from the Ticket Queue to Tier 2 Engineering in the Northwind Support Hub. You then notify the customer with a canned response.

## Prerequisites

- An active Enterprise SLA tier license. Escalation on Standard or Pro tiers fails silently without creating a Tier 2 queue item. [C:product-access#3]
- Access to the Northwind Agent Console. [C:product-access#3]
- Agent role or permission required to escalate: [MISSING INFO - NEED HUMAN]

## Steps

1. Sign in to the Northwind Agent Console. [C:product-access#3]
2. Open the Ticket Queue (`Agent Console > Ticket Queue`). [C:product-access#3]
3. Select the red flame icon next to the target ticket ID. [C:product-access#3]
4. Select `Tier 2 Engineering` from the escalation dropdown menu. [C:product-access#3]
5. Select **Submit**. [C:product-access#3]
6. Send the canned response template `ESC-99` to the customer. [C:product-access#3]
   [MISSING INFO - NEED HUMAN: which screen or control to use to send the template]
7. Check that the ticket status shows `Escalated`. [C:product-access#3]

## Example

You are an agent with a high-priority ticket from a customer on the Enterprise SLA tier.

1. You sign in to the Northwind Agent Console and open the Ticket Queue. [C:product-access#3]
2. You select the red flame icon next to the ticket ID. [C:product-access#3]
3. You select `Tier 2 Engineering` from the dropdown menu and select **Submit**. [C:product-access#3]
4. You send the `ESC-99` canned response to the customer. [C:product-access#3]
5. You check that the ticket status shows `Escalated`. [C:product-access#3]

## Troubleshooting

- **Escalation fails with no error message.** Escalation on Standard or Pro SLA tiers fails silently. It does not create a Tier 2 queue item. Confirm the customer has an Enterprise SLA tier before you start. [C:product-access#3]
- **Ticket does not show `Escalated`.** The status changes to `Escalated` upon successful submission. Escalation on Standard or Pro SLA tiers fails silently without creating a Tier 2 queue item. [C:product-access#3]
- **Customer is on a Standard or Pro tier.** Resolution: [MISSING INFO - NEED HUMAN]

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

<!-- approved=true -->
