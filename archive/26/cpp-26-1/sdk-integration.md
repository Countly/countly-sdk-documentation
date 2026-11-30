---
title: "C++ (26.1) > SDK Integration"
id: 29703740642716
url: https://support.countly.com/hc/en-us/articles/29703740642716-C-26-1
section: "SDK Archive"
edited_at: 2026-08-19T13:41:45Z
page: ../cpp-26-1.md
---

## SDK Integration

### Minimal Setup

Before you can use any functionality, you have to initiate the SDK.

The shortest way to initiate the SDK is with this code snippet:

```cpp
cly::Countly& countly = cly::Countly::getInstance();
countly.setDeviceID("test-device-id");
countly.start("YOUR_APP_KEY", "https://try.count.ly", 443, true);
```

Here, you have to provide your appKey, and your Countly server URL. Please check [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KX44C9SF48WRPQNCP3) for more information on how to acquire your application key (APP_KEY) and server URL.

The third parameter with type`int` is a virtual port number and it is an optional parameter with a default value of **0** (expected range is 0 to 65535).
The last `bool` parameter is also optional with the default value of `false`. When you set this value to `true` SDK automatically extends the session every 60 seconds.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration, you can learn more about methods to verify it from [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KXE6YKVETHDWPP8J3K).

### SDK Data Storage

In its unconfigured state, the SDK stores everything in memory.

There is an alternative SDK configuration option where the SDK will try to save data peristently with SQLite. In that case you would provide a path and filename where the database would be located. More information on that can be found [here](../cpp-26-1.md#setting-up-sqlite-storage).

### SDK Notes

To access the Countly Global Instance use the following code snippet:

```cpp
cly::Countly::getInstance()
```
