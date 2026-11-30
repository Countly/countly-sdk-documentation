---
title: "iOS, watchOS, tvOS & macOS (25.4) > Other Features and Notes > Attribution"
id: 25602113670044
url: https://support.countly.com/hc/en-us/articles/25602113670044-iOS-watchOS-tvOS-macOS-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:27Z
page: ../../ios-watchos-tvos-macos-25-4.md
---

### Attribution

#### Direct Attribution

You can record direct attribution with campaign type and data.
Currently supported campaign types are `countly` and `_special_test`.
Campaign data has to be JSON string in `{"cid":"CAMPAIGN_ID", "cuid":"CAMPAIGN_USER_ID"}` format.
Calls to this method will be ignored if consent for `CLYConsentAttribution` is not given, while `requiresConsent` flag is set on initial configuration.

**Objective-C**

```objectivec
NSString* campaignData = @"{\"keyA\":\"valueA\",\"keyB\":\"valueB\"}";
[Countly.sharedInstance recordDirectAttributionWithCampaignType:@"countly" andCampaignData:campaignData];
```

**Swift**

```swift
let campaignData = "{\"keyA\":\"valueA\",\"keyB\":\"valueB\"}"
Countly.sharedInstance().recordDirectAttribution(withCampaignType: "countly", andCampaignData: campaignData)
```

#### Indirect Attribution

You can record indirect attribution with given key-value pairs.
Keys could be a predefined `CLYAttributionKeyIDFA` or `CLYAttributionKeyADID` or any non-zero length valid string.
Calls to this method will be ignored if consent for `CLYConsentAttribution` is not given, while `requiresConsent` flag is set on initial configuration.

**Objective-C**

```objectivec
[Countly.sharedInstance recordIndirectAttribution:@{CLYAttributionKeyADID: @"value", @"key1": @"value1", @"key2": @"value2"}];
```

**Swift**

```swift
Countly.sharedInstance().recordIndirectAttribution([CLYAttributionKey.ADID.rawValue: "value", "key1": "value1", "key2": "value2"])
```

For obtaining IDFA please see: [https://developer.apple.com/documentation/adsupport/asidentifiermanager/1614151-advertisingidentifier?language=objc](https://developer.apple.com/documentation/adsupport/asidentifiermanager/1614151-advertisingidentifier?language=objc)

And for App Tracking Transparency permission required on iOS 14.5+ please see: [https://developer.apple.com/documentation/apptrackingtransparency?language=objc](https://developer.apple.com/documentation/apptrackingtransparency?language=objc)
