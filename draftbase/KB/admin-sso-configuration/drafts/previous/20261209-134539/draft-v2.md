# Configure Northwind Admin Center single sign-on

Version: 1.0
Last updated: 2026-12-09

## Overview

Configure SAML single sign-on and map identity-provider groups to Northwind roles. [KB-06]


## Prerequisites

- You need Organization Owner permissions. [KB-06]


## Steps

1. Open Settings > Security > Single Sign-On in Northwind Admin Center. [KB-06]

2. Paste the identity provider's SAML 2.0 Metadata URL. [KB-06]

3. Download the Northwind Service Provider certificate and upload it to the identity provider. [KB-06]

4. Test authentication with a non-admin test account before enforcing SSO organization-wide. [KB-06]

5. Map identity-provider groups to Support_Agent, Supply_Planner, Store_Manager, or Finance_Controller. [KB-06]


## Example

Test SSO with a non-admin account before enabling it for the organization. [KB-06]


## Troubleshooting

Role mapping changes take effect on the user's next sign-in. [KB-06]

<!-- approved=true -->
