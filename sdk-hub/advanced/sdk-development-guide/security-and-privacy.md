---
title: "SDK Development Guide > Security and Privacy"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## Security and Privacy

### Parameter Tampering

This is one of the preventive measures of Countly. If someone in the middle intercepts the request, it would be possible to change the data in the request and make another request with other data to the server or simply make random requests to the server through the retrieved `app_key`.

To prevent this from happening, the SDK should provide the option to send a checksum alongside the request data. To do so, it should be possible for the developer to provide some random string as SALT to the SDK as parameters or configuration options, for example `CountlyConfig.setParameterTamperingProtectionSalt(salt: String)`. The same salt is set in the app's settings on the server.

If this SALT is provided, right before making the request, the SDK should take all the payload it is about to send (the query string encoded body of the POST request, including the app_key and device_id) and make a sha256 hash of this data with the SALT appended, and append the hash as `checksum256={hash}`.

```text
if(salt){
  data += "&checksum256=" + sha256Hash(data + salt);
}
```

If SALT is not provided, the SDK should make ordinary requests without any checksums.

Rules for the checksum:

- **Every request** the SDK sends to the server carries it: requests to `/i`, and the read requests to `/o/sdk` and similar endpoints (remote config, feedback widget list, content, SDK Behavior Settings). Pages that the SDK opens in a web view (feedback widgets, content) don't carry it; their endpoints don't check it.
- **Last step:** the checksum is computed after every other parameter is final, including `rr`, over exactly the string that is sent, and `checksum256` is added as the last parameter. Changing anything after that, even re-encoding a value, makes the checksum fail.
- **Format:** the SHA-256 hash as hexadecimal text. The server compares it without regard to case.
- **Multipart requests** (requests that upload a file, such as a profile picture): the hash is computed over the text fields joined as `key=value` pairs with `&`, in the order they are sent, with the values not URL-encoded. The checksum is sent as one more text field, `checksum256`. The server rebuilds the same string from the fields it receives.
- **The salt itself** is never sent and never written to the logs (see Logging).

What the server does: if the app has a salt, the server checks every request. A request without a checksum, or with one that doesn't match, is rejected with HTTP 400 and the message "App does not exist", the same answer as for an unknown app key, so that the answer does not reveal whether an app key is valid. The SDK treats it like any other rejected request (see SDK Storage and Requests), so a wrong salt holds back every request until it is fixed. If the app has no salt, the checksum is ignored.

The server also still accepts an older SHA-1 checksum in a `checksum` parameter. New SDKs use only `checksum256`.

### Other Measures

Other security and privacy rules are described with the features they belong to:

- **Transport** - apps in production use an HTTPS server URL. Certificate pinning, where offered, needs one; pinning with an HTTP URL counts as an invalid URL (see Init Configuration).
- **Logs** - the salt, the values of custom request headers and other secrets never appear in log lines, and the app can keep console logs off in production builds (see Logging).
- **Web views** - an app that doesn't use content or feedback widgets can turn off every web view the SDK would show (see Web View UI in Init Configuration).
- **Consent** - with consent required, a feature collects nothing until its consent is given (see User Consent).
- **Location** - without location consent, or with location turned off, sessions carry the empty location, so that the server does not work out a location from the IP address (see Recording Location).
- **Links from the server** - links in push notifications, content and feedback widgets never open dangerous schemes such as "file", "javascript" or "intent", and the app can restrict them further (see Push Notifications and Content Zone).
- **Scripts from the dashboard** - browser SDKs load the heatmap overlay only from allowed dashboard addresses (see Heatmaps).
