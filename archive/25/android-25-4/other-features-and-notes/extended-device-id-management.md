---
title: "Android (25.4) > Other Features and Notes > Extended Device ID Management"
id: 25399944852892
url: https://support.countly.com/hc/en-us/articles/25399944852892-Android-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:29Z
page: ../../android-25-4.md
---

### Extended Device ID Management

In case your application authenticates users, you might want to change the ID to the one in your backend after he has logged in. This helps you identify a specific user with a specific ID on a device he logs in, and the same scenario can also be used in cases this user logs in using a different way (e.g another tablet, another mobile phone, or web). In this case, any data stored in your Countly server database associated with the current device ID will be transferred (merged) into user profile with device id you specified in the following method call:

> [!WARNING]
> **Performance risk.** Changing device id with server merging results in huge load on server as it is rewriting all the user history. This should be done only once per user.

```java
Countly.sharedInstance().deviceId().changeWithMerge("new device ID")
```

In other circumstances, you might want to track information about another separate user that starts using your app (changing apps account), or your app enters a state where you no longer can verify the identity of the current user (user logs out). In that case, you can change the current device ID to a new one without merging their data. You would call:

```java
Countly.sharedInstance().deviceId().changeWithoutMerge("new device ID")
```

Doing it this way, will not merge the previously acquired data with the new id.

Do note that every time you change your deviceId without a merge, it will be interpreted as a new user. Therefore implementing id management in a bad way could inflate the users count by quite a lot.

The worst would be to not merge device id on login and generate a new random ID on logout. This way, by repeatedly logging in and out one could generate an infinite amount of users.

So the recommendation is (depending on your apps use case) either to keep the same deviceId even if the user logs out or to have a predetermined deviceId for when the users on the specific device logs out. The first method would not inflate the user count, but not viable for single device, multiple users use case. The second would create a "multi-user" id for every device and possibly slightly inflate the user count.
