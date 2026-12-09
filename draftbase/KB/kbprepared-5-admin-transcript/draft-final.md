# Configure Northwind Admin Center single sign-on

Version: 1.0
Last updated: 2026-12-09

## Overview

Configure SAML single sign-on and map identity-provider groups to Northwind roles.


## Prerequisites

- You need Organization Owner permissions.


## Steps

1. Open Settings > Security > Single Sign-On in Northwind Admin Center.

2. Paste the identity provider's SAML 2.0 Metadata URL.

3. Download the Northwind Service Provider certificate and upload it to the identity provider.

4. Test authentication with a non-admin test account before enforcing SSO organization-wide.

5. Map identity-provider groups to Support_Agent, Supply_Planner, Store_Manager, or Finance_Controller.


## Example

Test SSO with a non-admin account before enabling it for the organization.


## Troubleshooting

Role mapping changes take effect on the user's next sign-in.

<!-- approved=true -->
