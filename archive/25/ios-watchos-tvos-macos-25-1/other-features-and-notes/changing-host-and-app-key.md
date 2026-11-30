---
title: "iOS, watchOS, tvOS & macOS (25.1) > Other Features and Notes > Changing Host and App Key"
id: 19627972441500
url: https://support.countly.com/hc/en-us/articles/19627972441500-iOS-watchOS-tvOS-macOS-25-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:32Z
page: ../../ios-watchos-tvos-macos-25-1.md
---

### Changing Host and App Key

#### App Key

##### Changing App Key

You can configure the current app key after you started the SDK using `setNewAppKey:`method:

**Objective-C**

```objectivec
[Countly.sharedInstance setNewAppKey:@"NewAppKey"];
```

**Swift**

```swift
Countly.sharedInstance().setNewAppKey("NewAppKey")
```

The new app key will be used for all the new requests after setting it. Requests already queued previously, will keep using the old app key. Before switching to new app key, this method suspends the SDK and resumes it immediately after the new key is set. The new app key needs to be a non-zero length string, otherwise the method call is ignored. `recordPushNotificationToken` and `updateRemoteConfigWithCompletionHandler:` methods may need to be manually called again after the app key change.

##### Replacing App Keys in Queue

You can replace different app keys in the request queue with the current app key using `replaceAllAppKeysInQueueWithCurrentAppKey`method:

**Objective-C**

```objectivec
[Countly.sharedInstance replaceAllAppKeysInQueueWithCurrentAppKey];
```

**Swift**

```swift
Countly.sharedInstance().replaceAllAppKeysInQueueWithCurrentAppKey()
```

In request queue, if there are any request whose app key is different than the current app key, these requests' app key will be replaced with the current app key.

##### Removing App Keys from Queue

You can remove requests whose app key is different than the current app key in the request queue using `removeDifferentAppKeysFromQueue`method:

**Objective-C**

```objectivec
[Countly.sharedInstance removeDifferentAppKeysFromQueue];
```

**Swift**

```swift
Countly.sharedInstance().removeDifferentAppKeysFromQueue()
```

#### Host

##### Changing Host

You can configure the host even after you started the SDK using `setNewHost:`method:

**Objective-C**

```objectivec
[Countly.sharedInstance setNewHost:@"https://example.com"];
```

**Swift**

```swift
Countly.sharedInstance().setNewHost("https://example.com")
```

Requests that are already queued before changing the host will also be using the new host. The new host needs to be a non-zero length string, otherwise it is ignored. `recordPushNotificationToken` and `updateRemoteConfigWithCompletionHandler:` methods may need to be manually called again after the host change.

You can further specify your optional settings on the `CountlyConfig`:
