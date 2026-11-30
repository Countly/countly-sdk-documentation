---
title: "A Deeper Look at SDK Concepts > Common SSL Certificate Problems"
id: 9290669873305
url: https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts
section: "Advanced"
edited_at: 2026-11-30T13:15:48Z
page: ../a-deeper-look-at-sdk-concepts.md
---

## Common SSL Certificate Problems

Problems might be encountered related to SSL or certificate exceptions. [Here](https://developer.android.com/privacy-and-security/security-ssl) is a list of common reasons for issues in Android.

Sometimes a good way of exploring the cause of the problem is the same openssl certificate command:

```bash
openssl s_client -connect xxx.server.ly:443 -showcerts
```

Example output might look like this:

```bash
0056931101000000:error:10080002:BIO routines:BIO_lookup_ex:system lib:crypto/bio/bio_addr.c:738:nodename nor servname provided, or not known
connect:errno=0
```

Its error codes may lead to a solution.

A common issue, which can be encountered is that the server's certificate does not contain the full chain of trust in it and it shows only 1 entry. In such cases, [this](https://serverfault.com/questions/875297/verify-return-code-21-unable-to-verify-the-first-certificate-lets-encrypt-apa) may be helpful.
