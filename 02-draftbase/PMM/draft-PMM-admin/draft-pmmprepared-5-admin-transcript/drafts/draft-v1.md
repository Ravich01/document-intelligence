[00:00:02] Admin Lead: Hey team, here is how you configure SAML 2.0 Single Sign-On and assign role-based access in Northwind Admin Center.
[00:00:11] Admin Lead: First, you need Organization Owner permissions. Go to Settings > Security > Single Sign-On.
[00:00:19] Admin Lead: Paste your Identity Provider's Metadata URL—we support Okta, Entra ID, and Google Workspace—and download the Northwind Service Provider certificate.
[00:00:31] Admin Lead: After saving the SSO config, test the connection using a non-admin test account before enforcing SSO for everyone, or you might lock yourself out!
[00:00:42] Admin Lead: Finally, map your IdP groups to Northwind roles: `Support_Agent`, `Supply_Planner`, `Store_Manager`, or `Finance_Controller`. Changes take effect on the user's next sign in.

<!-- approved=true -->
