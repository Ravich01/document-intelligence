[00:00:04] SPEAKER 1: Okay so, um, welcome. Today we're gonna walk through how to, you know, sign in to the Northwind App.
[00:00:12] SPEAKER 1: Uh, first open the sign-in page in your browser.
[00:00:18] SPEAKER 2: Right, and then you type your work email and your password.
[00:00:24] SPEAKER 1: Yeah, then hit Sign in. If you get locked out after five failed tries, wait fifteen minutes. That's the lockout.
[00:00:37] SPEAKER 2: If you forgot your password, click Forgot password, enter your email, and the reset link is good for thirty minutes.
[00:00:50] SPEAKER 1: Next, two-step verification. Go to Settings, then Security, then Two-step verification, turn it on, and scan the QR code with your authenticator app.
[00:01:08] SPEAKER 2: Oh, and the export thing. Open a project, hit Export, pick CSV. It handles up to ten thousand rows.
[00:01:19] SPEAKER 1: Also the exports finish in about an hour for big files, I think. Like, usually.
[00:01:27] SPEAKER 2: Cool, that's basically it. Oh, the logo's blue now, btw.
[00:01:33] SPEAKER 1: Right, the logo. Okay, that's the demo.

# Product Marketing Demo Recording: Automated Low-Stock Reordering

**Source Type:** Recorded PMM Walkthrough (Transcript)  
**Module:** Supply Chain (v8.4)  
**Status:** Raw Transcript — Needs Drafting & Cleanup  

---

[00:00:03] Priya (Product Marketing Manager): Hey everyone, welcome to our quick Product Marketing walkthrough of the revolutionary automated replenishment feature in AcmeCloud Supply Chain.
[00:00:14] Priya (Product Marketing Manager): Um, so the big story for buyers here is eliminating manual morning stock checks. Historically, warehouse teams had to utilize spreadsheets every single day just to spot low-stock SKUs, which caused costly stockouts.
[00:00:26] Raj (Solutions Engineer): Right, and now when you login to AcmeCloud Supply Chain, you just click on Inventory > Warehouse Rules and set an automated reorder threshold per SKU.
[00:00:38] Priya (Product Marketing Manager): Love how seamless that is! What if a mid-market distributor wants to onboard 5,000 SKUs at once?
[00:00:46] Raj (Solutions Engineer): They can do a bulk CSV upload right on that same screen. Just make sure the CSV has the columns `sku_id`, `min_qty`, and `supplier_code`, and keep the file under 5 MB—anything over 5 MB throws an HTTP 413 error.
[00:00:59] Priya (Product Marketing Manager): And for our CFO and Finance Controller messaging—let's highlight the spend guardrail. Any auto-generated purchase order over $10,000 pauses for Finance Manager approval, while orders at or below $10,000 go straight to the vendor EDI endpoint automatically.
[00:01:14] Raj (Solutions Engineer): Exactly. That gives operations teams blazing-fast replenishment without losing financial control.

<!-- approved=true -->
