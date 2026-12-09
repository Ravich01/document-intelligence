[00:00:02] Admin Lead: Hey team, here is how you configure SAML 2.0 Single Sign-On and assign role-based access in Northwind Admin Center.
[00:00:11] Admin Lead: First, you need Organization Owner permissions. Go to Settings > Security > Single Sign-On.
[00:00:19] Admin Lead: Paste your Identity Provider's Metadata URL—we support Okta, Entra ID, and Google Workspace—and download the Northwind Service Provider certificate.
[00:00:31] Admin Lead: After saving the SSO config, test the connection using a non-admin test account before enforcing SSO for everyone, or you might lock yourself out!
[00:00:42] Admin Lead: Finally, map your IdP groups to Northwind roles: `Support_Agent`, `Supply_Planner`, `Store_Manager`, or `Finance_Controller`. Changes take effect on the user's next sign in.

# Configure SAML 2.0 Single Sign-On and role mapping in Northwind Admin Center

Version: 8.4
Last updated: [MISSING INFO - NEED HUMAN]

## Overview

You set up SAML 2.0 Single Sign-On (SSO) in Northwind Admin Center. You then map your identity provider (IdP) groups to Northwind roles.

## Prerequisites

- Organization Owner permissions
- An account with a supported IdP: Okta, Microsoft Entra ID, or Google Workspace
- The SAML 2.0 Metadata URL from your IdP
- A non-admin test account

## Steps

1. Go to Settings > Security > Single Sign-On. [C:product-access#7]
2. Paste the IdP SAML 2.0 Metadata URL into Northwind Admin Center. [C:product-access#7]
3. Download the Northwind Service Provider (SP) certificate. [C:product-access#7]
4. Upload the certificate to your IdP. [C:product-access#7]
5. [MISSING INFO - NEED HUMAN] The source says to save the SSO configuration. The chunks do not give the control label for saving.
6. Test authentication with a non-admin test account before you enforce SSO organization-wide. [C:product-access#7]
7. Map your IdP groups to the Northwind roles `Support_Agent`, `Supply_Planner`, `Store_Manager`, or `Finance_Controller`. [C:product-access#7]
8. [MISSING INFO - NEED HUMAN] The chunks do not state where in Admin Center you map groups to roles, or how you enforce SSO.

## Example

You are an Organization Owner who uses Okta.

1. Open Settings > Security > Single Sign-On.
2. Paste the Okta SAML 2.0 Metadata URL: [MISSING INFO - NEED HUMAN].
3. Download the Northwind SP certificate and upload it to Okta.
4. Sign in with a non-admin test account to confirm authentication works.
5. Map your Okta finance group to the `Finance_Controller` role.
6. Ask the affected users to sign in again so the mapping takes effect.

## Troubleshooting

- **Administrator lockout:** Enforcing SSO before you test can lock out administrators. Always test with a non-admin test account first. [C:product-access#7]
- **Role changes not visible:** Role mapping changes take effect on the user's next sign-in. [C:product-access#7]
- **IdP not supported:** Only Okta, Microsoft Entra ID, and Google Workspace are supported. [C:product-access#7]
- **Cannot open the SSO page:** Check that you have Organization Owner permissions. [C:product-access#7]

<!-- approved=true -->
