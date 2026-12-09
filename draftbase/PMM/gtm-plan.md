# Northwind App 26.12 Go-to-Market Plan

Version: 1.0  
Last updated: 2026-12-09

## Overview

This draft organizes the supplied consolidated 26.12 release notes into a cross-module launch plan. It uses the release notes as its source; product claims have not been independently reconciled against the knowledge base.

## Launch decisions to confirm

- **Release date and availability:** [MISSING INFO - NEED HUMAN]
- **Primary launch objective and target outcome:** [MISSING INFO - NEED HUMAN]
- **Priority audience and launch positioning:** [MISSING INFO - NEED HUMAN]
- **Approved channels, budget, and campaign owners:** [MISSING INFO - NEED HUMAN]
- **Success metrics and reporting owner:** [MISSING INFO - NEED HUMAN]
- **Pricing or packaging changes:** [MISSING INFO - NEED HUMAN]

## Release scope and audiences

| Module | Release highlights | Audiences named in the release notes |
|---|---|---|
| Admin Staff | HR-directory-driven onboarding and offboarding; audit-log filtering; bulk user import; license utilization alerts; visitor badges and desk booking. | IT, HR, office, security, and system administrators; department heads |
| Retail | Scheduled exports; remembered-device sign-in; endless-aisle ordering with ship-to-home fulfillment. | Team administrators, all users, analysts, store associates, integration developers |
| Finance | Revenue-recognition schedules; 13-week cash-flow forecasts; receivables dunning; journal-entry upload validation. | Revenue accountants, financial planners, accounts-receivable specialists, staff accountants |
| Customer Support | AI-assisted ticket routing; conversation merging; knowledge-base widget; sentiment indicators; SLA timer and CSAT improvements; language detection and translation. | Support agents and support administrators |
| Supply Chain | Carrier exception alerts; vendor scorecards; purchase-order discrepancy resolution; customs HS-code validation; demand forecasting; reverse-logistics labels. | Logistics coordinators, procurement specialists, warehouse operators, trade-compliance specialists, inventory planners |

**Source:** The module summaries and audiences above come from the supplied consolidated 26.12 release-notes HTML. Confirm each item with the release owner before publishing.

## Draft message framework

### Release-level message

**Draft:** Northwind App 26.12 includes module-specific changes across administration, retail, finance, customer support, and supply chain.

This describes the release notes without promising a business outcome. Confirm the primary customer problem, positioning, and approved headline before using it externally.

### Proof points for review

- The Admin Staff dashboard is reported as 40% faster for large teams. Confirm the measurement method, comparison baseline, and approval for external use.
- Supply Chain lot-traceability search is reported to resolve batch genealogy in under 3 seconds. Confirm the tested conditions and approval for external use.
- Automated language detection and inline translation are listed for 25 supported languages. Confirm the language list and availability before publication.
- Other capabilities and actions are summarized in the module table. Keep each claim tied to its module release-note section.

## Recommended launch workstreams

Dates, owners, and channels are not specified in the source. Assign them during launch review.

### Before release

1. Confirm the release date, availability, objectives, priority audiences, and launch owner. [MISSING INFO - NEED HUMAN]
2. Verify each feature, audience, action, performance statement, and issue with its product owner.
3. Confirm whether the reported performance metrics and language count are approved for external messaging.
4. Prepare audience-specific release notes and enablement materials for the modules included in this release.
5. Approve customer communications, channels, budget, and measurement plan. [MISSING INFO - NEED HUMAN]

### Release readiness

1. Review the breaking Retail export API change and confirm integration-developer communications and migration guidance.
2. Confirm support guidance for Android notifications that may arrive up to 5 minutes late.
3. Confirm customer guidance for the Finance audit-trail issue affecting journal entries exceeding 200 line items.
4. Confirm customer guidance for Supply Chain dead-stock reports that exclude quarantined inventory in bonded storage.
5. Obtain product, support, legal, and marketing approvals before publication. [MISSING INFO - NEED HUMAN]

### Launch and follow-up

1. Publish approved module-specific release notes through the confirmed channels. [MISSING INFO - NEED HUMAN]
2. Enable Sales and Support with approved feature summaries, required customer actions, and known issues.
3. Review the agreed launch metrics with the named reporting owner. [MISSING INFO - NEED HUMAN]
4. Record customer feedback, issue trends, and follow-up owners. [MISSING INFO - NEED HUMAN]

## Customer actions and launch risks

| Item | Required action or known issue | Launch handling |
|---|---|---|
| Retail export API | The legacy v1 export API is removed; integration developers must migrate to the v2 export endpoint before upgrading. | Confirm upgrade timing and publish an approved migration notice. |
| Retail ship-to-home | Store associates can enable Ship-to-Home Routing in Store Fulfillment Settings for endless-aisle kiosk mode. | Include the setting path in the relevant enablement material. |
| Admin HRIS sync | IT administrators connect HRIS directory sync in Identity Settings to use automated onboarding and offboarding. | Confirm prerequisites and supported HRIS systems. [MISSING INFO - NEED HUMAN] |
| Admin license alerts | System administrators set the inactivity threshold in License Management. | Confirm the default threshold and intended audience. [MISSING INFO - NEED HUMAN] |
| Customer Support knowledge widget | Support administrators enable the Knowledge Base widget in Portal Settings. | Confirm setup guidance and support ownership. |
| Customer Support CSAT timing | Support administrators configure the CSAT delay timer in Notification Settings. | Confirm the intended default and customer impact. [MISSING INFO - NEED HUMAN] |
| Android notifications | Notifications may arrive up to 5 minutes late; the release notes advise users to check notification settings after update. | Include the stated workaround in support guidance. |
| Finance audit trail | Audit-trail export may truncate approval timestamps for journal entries exceeding 200 line items. | Confirm severity, scope, workaround, and owner. [MISSING INFO - NEED HUMAN] |
| Supply Chain dead-stock reports | Reports exclude quarantined inventory held in bonded storage locations. | Confirm affected workflows and customer guidance. [MISSING INFO - NEED HUMAN] |

## Suggested asset checklist

- [ ] Approved release narrative and positioning. [MISSING INFO - NEED HUMAN]
- [ ] Module-specific external release notes.
- [ ] Internal Support and Sales brief with customer actions and known issues.
- [ ] Retail API v1-to-v2 migration communication.
- [ ] Setup guidance for HRIS sync, license alerts, and the Support knowledge widget.
- [ ] Approved channel plan, launch calendar, and success metrics. [MISSING INFO - NEED HUMAN]

## Review gate

Before publication, confirm that every external claim matches the approved release notes, terminology follows `samples/terms.csv`, all reported metrics are approved, known issues are disclosed appropriately, and human owners have completed every `[MISSING INFO - NEED HUMAN]` item.

<!-- approved=true -->
