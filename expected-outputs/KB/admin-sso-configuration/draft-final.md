# Configure SAML 2.0 Single Sign-On and role mapping in Northwind Admin Center

Version: 8.4 [C:product-access#2]
Last updated: [MISSING INFO - NEED HUMAN]

## Overview

You set up SAML 2.0 Single Sign-On (SSO) in Northwind Admin Center. You then map your identity provider (IdP) groups to Northwind roles.

## Prerequisites

- Organization Owner permissions [C:product-access#7]
- An account with a supported IdP: Okta, Microsoft Entra ID, or Google Workspace [C:product-access#7]

## Steps

1. Go to Settings > Security > Single Sign-On. [C:product-access#7]
2. Paste the IdP SAML 2.0 Metadata URL into Northwind Admin Center. [C:product-access#7]
   [MISSING INFO - NEED HUMAN] Name of the Metadata URL field.
3. Download the Northwind Service Provider (SP) certificate. [C:product-access#7]
   [MISSING INFO - NEED HUMAN] Name of the download control.
4. Upload the certificate to your IdP. [C:product-access#7]
5. Save the SSO configuration.
   [MISSING INFO - NEED HUMAN] The chunks do not confirm this step or the label of the save control.
6. Test authentication with a non-admin test account before you enforce SSO organization-wide. [C:product-access#7]
   [MISSING INFO - NEED HUMAN] The sequence of testing and role mapping (step 7) is unconfirmed.
7. Map your IdP groups to the Northwind roles `Support_Agent`, `Supply_Planner`, `Store_Manager`, or `Finance_Controller`. [C:product-access#7]
   [MISSING INFO - NEED HUMAN] Location in Admin Center for mapping groups to roles.
8. Enforce SSO for the organization. [C:product-access#7]
   [MISSING INFO - NEED HUMAN] Location or control for enforcing SSO.

## Example

You are an Organization Owner who uses Okta. The group name in step 7 is an illustration. Use your own group name.

1. Open Settings > Security > Single Sign-On. [C:product-access#7]
2. Paste the Okta SAML 2.0 Metadata URL: `<your Okta SAML 2.0 Metadata URL>`. [C:product-access#7]

3. Download the Northwind SP certificate and upload it to Okta. [C:product-access#7]

4. Save the SSO configuration.

5. Sign in with a non-admin test account to confirm authentication works. [C:product-access#7]
   [MISSING INFO - NEED HUMAN] The sequence of testing and role mapping (step 6) is unconfirmed.
6. Map `<your IdP finance group>` to the `Finance_Controller` role. [C:product-access#7]

7. Enforce SSO for the organization after the test succeeds. [C:product-access#7]


The role mapping change takes effect on the user's next sign-in. [C:product-access#7]

## Troubleshooting

- **Administrator lockout:** Enforcing SSO before you test can lock out administrators. Always test with a non-admin test account first. [C:product-access#7]
- **Role changes not visible:** Role mapping changes take effect on the user's next sign-in. [C:product-access#7]
- **IdP not supported:** Only Okta, Microsoft Entra ID, and Google Workspace are supported. [C:product-access#7]
- **Required permissions:** Setting up SSO requires Organization Owner permissions. [C:product-access#7]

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
