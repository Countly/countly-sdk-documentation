---
title: "C++ (26.1) > Security and Privacy"
id: 29703740642716
url: https://support.countly.com/hc/en-us/articles/29703740642716-C-26-1
section: "SDK Archive"
edited_at: 2026-08-19T13:41:45Z
page: ../cpp-26-1.md
---

## Security and Privacy

### Parameter Tamper Protection

You may set an optional `salt` to be used for calculating the checksum of requested data which will be sent with each request, using the `&checksum` field. You will need to set the exact same `salt` on the Countly server. If the `salt` on the Countly server is set, all requests would be checked for the validity of the `&checksum` the field before being processed.

```cpp
cly::Countly::getInstance().setSalt("salt");
```

You can also manually calculate the checksum for request data using:

```cpp
std::string checksum = cly::Countly::getInstance().calculateChecksum("salt", "request_data");
```
