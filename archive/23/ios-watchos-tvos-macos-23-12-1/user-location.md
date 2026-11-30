---
title: "iOS, watchOS, tvOS & macOS (23.12.1) > User Location"
id: 28072779184921
url: https://support.countly.com/hc/en-us/articles/28072779184921-iOS-watchOS-tvOS-macOS-23-12-1
section: "SDK Archive"
edited_at: 2024-01-26T13:03:28Z
page: ../ios-watchos-tvos-macos-23-12-1.md
---

## User Location

> [!NOTE]
> **Enterprise Edition Feature**
>
> This feature is only available with an [Enterprise Edition](https://count.ly/enterprise-edition) subscription.

### Setting Location

Countly allows you to send GeoLocation-based push notifications to your users. By default, the Countly Server uses the GeoIP database to deduce a user's location. However, if your app has a better mean of detecting location, you can send this information to the Countly Server by using the initial configuration properties or relevant methods.

Initial configuration properties can be set on the `CountlyConfig` object to be sent upon SDK initialization. These include:

- `location`: a CLLocationCoordinate2D struct specifying latitude and longitude
- `ISOCountryCode` an NSString in ISO 3166-1 alpha-2 format country code
- `city` an NSString specifying city name
- `IP` an NSString specifying an IP address in IPv4 or IPv6 format

**Objective-C**

```objectivec
config.location = (CLLocationCoordinate2D){35.6895,139.6917};

config.city = @"Tokyo";

config.ISOCountryCode = @"JP";

config.IP = @"255.255.255.255"
```

**Swift**

```swift
config.location = CLLocationCoordinate2D(latitude:35.6895, longitude: 139.6917)

config.city = "Tokyo"

config.ISOCountryCode = "JP"

config.IP = "255.255.255.255"
```

GeoLocation info recording methods can also be called at any time after the Countly iOS SDK has started. Values recorded using these methods will override the values specified upon initial configuration.

**Objective-C**

```objectivec
[Countly.sharedInstance recordLocation:(CLLocationCoordinate2D){35.6895,139.6917}];

[Countly.sharedInstance recordCity:@"Tokyo" andISOCountryCode:@"JP"];

[Countly.sharedInstance recordIP:@"255.255.255.255"];
```

**Swift**

```swift
Countly.sharedInstance().recordLocation(CLLocationCoordinate2D(latitude:33.6895, longitude:139.6917))

Countly.sharedInstance().recordCity("Tokyo", andISOCountryCode:"JP")

Countly.sharedInstance().recordIP("255.255.255.255")
```

Preferably you should use either location coordinate or city and country code pair.

### Disabling Location

Also during init, you can disable location:

**Objective-C**

```objectivec
config.disableLocation = YES;
```

**Swift**

```swift
config.disableLocation = true
```

GeoLocation info can also be disabled after init:

**Objective-C**

```objectivec
[Countly.sharedInstance disableLocationInfo];
```

**Swift**

```swift
Countly.sharedInstance().disableLocationInfo;
```

Once disabled, you can re-enable GeoLocation info by calling the `recordLocation:` or `recordCity:andISOCountryCode:` or `recordIP:` method.
