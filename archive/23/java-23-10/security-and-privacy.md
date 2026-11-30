---
title: "Java (23.10) > Security and Privacy"
id: 28213661170073
url: https://support.countly.com/hc/en-us/articles/28213661170073-Java-23-10
section: "SDK Archive"
edited_at: 2026-11-03T19:15:41Z
page: ../java-23-10.md
---

## Security and Privacy

### Parameter Tamper Protection

You may set the optional `salt` to be used for calculating the checksum of requested data, which will be sent with each request, using the `checksum` field. You will need to set the same salt on the Countly server. If the salt on the Countly server is selected, all requests will be checked for the validity of the `checksum` field before being processed.

```java
Config config = new Config(COUNTLY_SERVER_URL, COUNTLY_APP_KEY, sdkStorageRootDirectory);
config.enableParameterTamperingProtection("salt");
Countly.instance().init(config);
```
