---
title: "NodeJS > Security and Privacy"
id: 360037442892
url: https://support.countly.com/hc/en-us/articles/360037442892-NodeJS
section: "SDK Specs"
edited_at: 2026-12-28T10:31:55Z
page: ../nodejs.md
---

## Security and Privacy

### Parameter Tamper Protection

You can set an optional `salt` that the SDK uses to calculate a checksum of the request data. The SDK sends the checksum with each request, in the `checksum256` field. Set exactly the same salt on the Countly Server (**Management > Applications > Salt for checksumManage > General > Projects > Project information > Checksum salt**). When the salt is set on the server, every request is checked for a valid checksum before it is processed.

```javascript
Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/",
  salt: "your_salt"
});
```

> [!WARNING]
> Do not set a salt for an app that receives data from CountlyBulk. Countly servers do not process bulk data for apps that have a salt, and CountlyBulk prints a warning when `salt` is set.
