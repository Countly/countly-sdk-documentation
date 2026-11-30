---
title: "React Native (Bridge) (20.04) > Attribution analytics & install campaigns"
id: 900003765726
url: https://support.countly.com/hc/en-us/articles/900003765726-React-Native-Bridge-20-04
section: "SDK Archive"
edited_at: 2026-05-19T16:00:54Z
page: ../react-native-bridge-20-04.md
---

## Attribution analytics & install campaigns

> [!NOTE]
> **Minimum Countly SDK Version**
>
> This feature is only supported by the minimum SDK version 20.04.6.

[Countly Attribution Analytics](https://count.ly/attribution-analytics) allows you to measure your marketing campaign performance by attributing installs from specific campaigns. This feature is available for Countly Enterprise.

Call this before init.

```
// Enable to measure your marketing campaign performance by attributing installs from specific campaigns.
Countly.enableAttribution();
```

> [!NOTE]
> **Minimum Countly SDK Version**
>
> This feature is only supported by the minimum SDK version 20.04.8.

From version 20.04.8+ for iOS use `Countly.recordAttributionID("IDFA")` function instead of `Countly.enableAttribution()`

You can use `Countly.recordAttributionID` function to specify IDFA for campaign attribution

```
Countly.recordAttributionID("IDFA_VALUE_YOU_GET_FROM_THE_SYSTEM");
```

For iOS 14+ apple changes regarding Application tracking, you need to ask the user for permission to track Application.

For IDFA you can use this plugin, this plugin also supports iOS 14+ changes for Application tracking permission:
[https://github.com/ijunaid/react-native-advertising-id.git](https://github.com/ijunaid/react-native-advertising-id.git)

Here is how to use this plugin with Countly attribution feature:

```
npm install --save https://github.com/ijunaid/react-native-advertising-id.git

cd ./ios
pod install

NSUserTrackingUsageDescription
Add "Privacy - Tracking Usage Description" in your ios info.plist file.

#Example Code for Countly attribution feature to support iOS 14+.

import RNAdvertisingId from 'react-native-advertising-id';

if (Platform.OS.match("ios")) {
RNAdvertisingId.getAdvertisingId()
.then(response => {
Countly.recordAttributionID(response.advertisingId);
})
.catch(error => console.error(error));
}
else {
Countly.enableAttribution(); // Enable to measure your marketing campaign performance by attributing installs from specific campaigns.
}
```
